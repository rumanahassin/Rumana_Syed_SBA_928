"""Extract relevant competitor disclosures from annual reports."""

import hashlib
import re
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data" / "raw" / "competitors"
OUTPUT = ROOT / "data" / "raw" / "competitor_text"
MANIFEST = ROOT / "docs" / "competitor_checksums.sha256"

KEYWORDS = {
    "amazon_fy2025.pdf": [
        "online stores",
        "third-party seller services",
        "net sales by group",
        "net sales by segment",
        "north america segment",
        "international segment",
        "fulfillment",
    ],
    "walmart_fy2026.pdf": [
        "e-commerce sales",
        "ecommerce sales",
        "e-commerce related",
        "ecommerce related",
        "e-commerce net sales",
        "ecommerce net sales",
        "e-commerce",
        "ecommerce",
        "omnichannel",
        "digital advertising",
        "fulfillment services",
    ],
    "target_fy2025.pdf": [
        "digitally originated",
        "digitally-originated",
        "digital sales",
        "digital comparable sales",
        "same-day",
        "same day",
        "stores fulfilled",
        "store-fulfilled",
        "merchandise sales",
        "sales by channel",
    ],
}


def verify_checksums() -> None:
    """Validate source files against the recorded checksums."""
    lines = MANIFEST.read_text(encoding="utf-8").splitlines()

    if len(lines) != 3:
        raise ValueError("Expected three competitor checksums.")

    verified = set()

    for line in lines:
        expected, filename = line.split(maxsplit=1)
        path = ROOT / filename.lstrip("*")

        with path.open("rb") as file:
            actual = hashlib.file_digest(file, "sha256").hexdigest()

        if actual != expected:
            raise ValueError(f"Checksum mismatch: {path.name}")

        verified.add(path.name)

    if verified != set(KEYWORDS):
        raise ValueError("Unexpected competitor source files.")

    print("All three competitor checksums verified.")


def main() -> None:
    """Extract full text and keyword-matched evidence pages."""
    verify_checksums()
    OUTPUT.mkdir(parents=True, exist_ok=True)

    for filename, keywords in KEYWORDS.items():
        reader = PdfReader(SOURCE / filename)

        full_text = []
        relevant_pages = []
        matched_numbers = []
        empty_pages = []

        for number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if not text.strip():
                empty_pages.append(number)

            normalized = re.sub(
                r"\s+", " ", text.lower()
            )

            normalized = normalized.replace("\u2011", "-")
            normalized = normalized.replace("\u2013", "-")

            matches = [
                keyword
                for keyword in keywords
                if keyword in normalized
            ]

            page_text = (
                f"\n--- PDF PAGE {number} ---\n{text}"
            )

            full_text.append(page_text)

            if matches:
                matched_numbers.append(number)
                relevant_pages.append(
                    f"\n--- PDF PAGE {number} ---\n"
                    f"Matched keywords: {', '.join(matches)}\n"
                    f"{text}"
                )

        stem = Path(filename).stem

        full_path = OUTPUT / f"{stem}_full.txt"
        relevant_path = OUTPUT / f"{stem}_relevant.txt"

        full_path.write_text(
            "\n".join(full_text),
            encoding="utf-8",
        )

        relevant_path.write_text(
            "\n".join(relevant_pages),
            encoding="utf-8",
        )

        print(f"\nDocument: {filename}")
        print(f"Total PDF pages: {len(reader.pages)}")
        print(f"Relevant pages: {len(matched_numbers)}")
        print(f"Matched page numbers: {matched_numbers}")
        print(f"Pages without extracted text: {empty_pages}")
        print(f"Full text: {full_path.name}")
        print(f"Relevant text: {relevant_path.name}")

        if not relevant_pages:
            raise ValueError(
                f"No relevant disclosures found in {filename}"
            )

    print("\nCompetitor disclosure extraction completed.")


if __name__ == "__main__":
    main()
