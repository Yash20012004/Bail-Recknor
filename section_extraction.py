import re
import json

LEGAL_ACT_KEYWORDS = {
    "IPC": ["IPC", "Indian Penal Code"],
    "CrPC": ["CrPC", "Cr. P.C"],
    "PC Act": ["PC Act", "Prevention of Corruption Act"],
    "NDPS": ["NDPS"]
}


def extract_sections(text):
    extracted = []

    # Generic section pattern
    section_pattern = re.compile(
        r"Section\s+([\d]+(?:\([\w\d]+\))?(?:\s*r/w\s*[\d]+(?:\([\w\d]+\))?)?)",
        flags=re.I
    )

    for match in section_pattern.finditer(text):
        section_text = match.group(1)

        # Look around section for act name (context window)
        start, end = match.start(), match.end()
        context = text[max(0, start - 100): min(len(text), end + 100)]

        act_found = None
        for act, keywords in LEGAL_ACT_KEYWORDS.items():
            if any(k.lower() in context.lower() for k in keywords):
                act_found = act
                break

        extracted.append({
            "section": section_text.strip(),
            "act": act_found or "UNKNOWN"
        })

    return extracted


if __name__ == "__main__":
    with open("fir_cleaned_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    sections = extract_sections(text)

    print("Extracted Legal Sections:\n")
    print(json.dumps(sections, indent=4))

    with open("fir_sections.json", "w", encoding="utf-8") as f:
        json.dump(sections, f, indent=4)

    print("\nSections saved to fir_sections.json")
