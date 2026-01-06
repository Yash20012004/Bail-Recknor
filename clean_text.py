import re
import unicodedata


def normalize_unicode(text):
    """
    Fix broken unicode characters from OCR
    """
    text = unicodedata.normalize("NFKD", text)
    return text


def remove_noise(text):
    """
    Remove OCR junk symbols
    """
    # Remove non-informative symbols
    text = re.sub(r"[~`^_*<>|]", " ", text)

    # Remove isolated single letters (OCR noise)
    text = re.sub(r"\b[A-Z]\b", " ", text)

    # Remove repeated hyphens
    text = re.sub(r"-{2,}", "-", text)

    return text


def normalize_whitespace(text):
    """
    Fix spacing and line breaks
    """
    text = re.sub(r"\n{2,}", "\n", text)      # multiple newlines
    text = re.sub(r"[ \t]{2,}", " ", text)   # multiple spaces
    return text.strip()


def normalize_dates(text):
    """
    Convert all dates to DD-MM-YYYY
    """
    def replace_date(match):
        day, month, year = match.groups()
        return f"{day}-{month}-{year}"

    text = re.sub(
        r"\b(\d{2})[./](\d{2})[./](\d{4})\b",
        replace_date,
        text
    )
    return text


def normalize_sections(text):
    """
    Normalize legal section references
    """
    text = re.sub(r"\bsec\.?\s*", "Section ", text, flags=re.I)
    text = re.sub(r"\bu/s\.?\s*", "Section ", text, flags=re.I)
    text = re.sub(r"\bsection\s*", "Section ", text, flags=re.I)
    return text


def clean_fir_text(raw_text):
    text = normalize_unicode(raw_text)
    text = remove_noise(text)
    text = normalize_whitespace(text)
    text = normalize_dates(text)
    text = normalize_sections(text)
    return text


if __name__ == "__main__":
    with open("fir_raw_text.txt", "r", encoding="utf-8") as f:
        raw_text = f.read()

    cleaned_text = clean_fir_text(raw_text)

    with open("fir_cleaned_text.txt", "w", encoding="utf-8") as f:
        f.write(cleaned_text)

    print("Cleaned FIR text saved to fir_cleaned_text.txt")
