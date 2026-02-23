import json
import spacy
import re
from collections import defaultdict

nlp = spacy.load("en_core_web_sm")

# Load skill dictionary
with open("app/skill_extraction/skill_dictionary.json", "r") as f:
    SKILLS_DB = json.load(f)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s+.#]', ' ', text)
    return text

def extract_skills(text):
    text = clean_text(text)
    doc = nlp(text)

    extracted_skills = defaultdict(list)

    # Create list of tokens
    tokens = [token.lemma_.lower() for token in doc]

    # Create bigrams (for "machine learning", "deep learning")
    bigrams = [" ".join([tokens[i], tokens[i+1]]) 
               for i in range(len(tokens)-1)]

    all_terms = tokens + bigrams

    for category, skills in SKILLS_DB.items():
        for skill in skills:
            if skill.lower() in all_terms:
                extracted_skills[category].append(skill)

    # Remove duplicates
    for category in extracted_skills:
        extracted_skills[category] = list(set(extracted_skills[category]))

    return dict(extracted_skills)