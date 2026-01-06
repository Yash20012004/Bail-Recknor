import json
import re


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read().strip()


def extract_fir_metadata(text):
    metadata = {}

    fir_no = re.search(r"\bRC\d+\b", text)
    date = re.search(r"\b\d{2}-\d{2}-\d{4}\b", text)

    metadata["fir_number"] = fir_no.group() if fir_no else None
    metadata["fir_date"] = date.group() if date else None

    return metadata


def assemble_final_fir_json():
    # Load all intermediate outputs
    cleaned_text = load_text("fir_cleaned_text.txt")
    ner = load_json("fir_ner_entities.json")
    sections = load_json("fir_sections.json")
    summary = load_text("fir_summary.txt")

    # Metadata
    fir_metadata = extract_fir_metadata(cleaned_text)

    # Person role placeholders (next enhancement)
    persons = {
        "accused": [],
        "complainant": [],
        "other_persons": ner.get("PERSON", [])
    }

    # Dates
    dates = {
        "all_dates": ner.get("DATE", [])
    }

    final_fir = {
        "fir_metadata": fir_metadata,
        "persons": persons,
        "legal_sections": sections,
        "dates": dates,
        "organizations": ner.get("ORG", []),
        "locations": ner.get("GPE", []),
        "summary": summary
    }

    return final_fir


if __name__ == "__main__":
    final_output = assemble_final_fir_json()

    print("FINAL STRUCTURED FIR JSON\n")
    print(json.dumps(final_output, indent=4))

    with open("final_fir_output.json", "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=4)

    print("\n📁 Saved as final_fir_output.json")
