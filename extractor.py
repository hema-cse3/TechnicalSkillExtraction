import json
import spacy
from rapidfuzz import process
from aliases import aliases

nlp = spacy.load("en_core_web_sm")

def extract_skills(text):

    with open("skills/skills_database.json", "r") as file:
        data = json.load(file)

    skills = data["skills"]

    skill_map = {skill.lower(): skill for skill in skills}

    doc = nlp(text)

    words = [
        token.text.lower()
        for token in doc
        if not token.is_stop and not token.is_punct
    ]

    found = set()

    for word in words:

        if word in aliases:
            found.add(aliases[word])
            continue

        # Exact match
        if word in skill_map:
            found.add(skill_map[word])
            continue

        # Fuzzy match
        match = process.extractOne(word, list(skill_map.keys()))

        if len(word) > 3 and match and match[1] >= 85:
            found.add(skill_map[match[0]])

    return list(found)