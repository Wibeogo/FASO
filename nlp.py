# nlp.py
import csv
import difflib
import random
import os

CSV_PATH = "data/intents.csv"

def load_csv():
    """Charge le CSV et retourne un dict {pattern: [responses]}"""
    data = {}
    if not os.path.exists(CSV_PATH):
        return data
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            p = (row.get("pattern") or "").strip().lower()
            r = (row.get("response") or "").strip()
            if p and r:
                if p not in data:
                    data[p] = []
                data[p].append(r)
    return data

def save_to_csv(pattern, response):
    """Ajoute une nouvelle entrée dans le CSV"""
    file_exists = os.path.exists(CSV_PATH)
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        fieldnames = ["pattern", "response"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow({"pattern": pattern.lower(), "response": response})

def find_response(user_text, data, cutoff=0.6):
    """Trouve la meilleure réponse"""
    text = user_text.lower().strip()
    if not text:
        return "Tu n'as rien écrit."

    # match fuzzy
    matches = difflib.get_close_matches(text, data.keys(), n=1, cutoff=cutoff)
    if matches:
        responses = data[matches[0]]
        return random.choice(responses)

    return None
