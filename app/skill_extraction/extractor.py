import json
import spacy
import re
from spacy.matcher import PhraseMatcher
from collections import defaultdict

nlp = spacy.load("en_core_web_sm")

with open("app/skill_extraction/skill_dictionary.json", "r") as f:
    SKILLS_DB = json.load(f)

with open("app/skill_extraction/skill_aliases.json", "r") as f:
    ALIASES = json.load(f)


def clean_text(text):
    text = text.lower()
    text = text.replace(".", " ")
    text = re.sub(r'[^a-zA-Z0-9\s+-]', ' ', text)
    return text


def normalize_aliases(text):
    for alias, actual in ALIASES.items():
        pattern = r'\b' + re.escape(alias) + r'\b'
        text = re.sub(pattern, actual, text)
    return text


def build_matcher():
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    for category, skills in SKILLS_DB.items():
        patterns = [nlp(skill) for skill in skills]
        matcher.add(category, patterns)
    return matcher


def extract_skills(text):
    text = clean_text(text)
    text = normalize_aliases(text)

    doc = nlp(text)
    matcher = build_matcher()
    matches = matcher(doc)

    extracted = defaultdict(set)

    for match_id, start, end in matches:
        category = nlp.vocab.strings[match_id]
        skill = doc[start:end].text
        extracted[category].add(skill)

    return {k: list(v) for k, v in extracted.items()}