import spacy
import json

# Load spaCy model
nlp = spacy.load("en_core_web_sm")


def extract_named_entities(text):
    doc = nlp(text)

    entities = {
        "PERSON": set(),
        "DATE": set(),
        "ORG": set(),
        "GPE": set(),
        "MONEY": set()
    }

    for ent in doc.ents:
        if ent.label_ in entities:
            entities[ent.label_].add(ent.text)

    # Convert sets to lists
    for key in entities:
        entities[key] = list(entities[key])

    return entities


if __name__ == "__main__":
    with open("fir_cleaned_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    ner_results = extract_named_entities(text)

    print("Named Entities Extracted:\n")
    print(json.dumps(ner_results, indent=4))

    with open("fir_ner_entities.json", "w", encoding="utf-8") as f:
        json.dump(ner_results, f, indent=4)

    print("\nNER results saved to fir_ner_entities.json")
