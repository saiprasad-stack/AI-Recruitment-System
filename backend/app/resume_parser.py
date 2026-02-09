import spacy

nlp = spacy.load("en_core_web_sm")

def extract_skills(text: str):
    doc = nlp(text.lower())
    skills = []

    for token in doc:
        if token.pos_ == "NOUN":
            skills.append(token.text)

    return list(set(skills))
