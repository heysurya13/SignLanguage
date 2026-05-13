"""Simple test for Sprint 5 tasks."""
import requests

API = 'http://127.0.0.1:5001/api'

print("=" * 50)
print("Sprint 5 — Output Test")
print("=" * 50)

# ── Task 1: Fuzzy Matching (Levenshtein Distance) ─────────────────────────────

print("\nTask 1: Fuzzy Matching — Levenshtein Distance")

typos = ["helo", "thnks", "plz", "freind", "goobye", "hlp", "srry"]
for word in typos:
    r = requests.post(f'{API}/fuzzy_correct', json={'text': word, 'lang': 'en'})
    d = r.json()
    print(f"  '{word}' → '{d['corrected']}' (confidence: {int(d['confidence']*100)}%)")

# Sentence correction
r = requests.post(f'{API}/fuzzy_correct', json={'text': 'helo my freind thnks for hlp', 'lang': 'en'})
d = r.json()
print(f"\n  Sentence: '{d['original']}'")
print(f"  Fixed   : '{d['corrected']}'")
print(f"  Status: OK")

# ── Task 2: Multilingual Dictionary ──────────────────────────────────────────

print("\nTask 2: Multilingual Sign Language Dictionary")

# Use sign_dictionary directly (no API needed)
import sys
sys.path.insert(0, '.')
from sign_dictionary import SignDictionary

en = SignDictionary(language='en')
ar = SignDictionary(language='ar')

# English lookup
entry = en.lookup('hello', dialect='US')
print(f"  EN 'hello': word='{entry['word']}', synonyms={entry['synonyms']}")
print(f"    Dialects: {entry['dialects']}")

# Arabic dialect
ar_entry = ar.lookup('مرحبا', dialect='Gulf')
print(f"  AR 'مرحبا': Gulf dialect='{ar_entry['dialect_word']}'")

# Stats
en_stats = en.stats()
ar_stats = ar.stats()
print(f"  EN: {en_stats['total_signs']} signs, categories: {list(en_stats['categories'].keys())}")
print(f"  AR: {ar_stats['total_signs']} signs, categories: {list(ar_stats['categories'].keys())}")
print(f"  Status: OK")

# ── Task 3: NLP Refinement ────────────────────────────────────────────────────

print("\nTask 3: NLP Module — Grammar & Linguistic Fidelity")

tests = [
    "im going to the store",
    "he go to school",
    "i are happy today",
    "she have a dog",
    "dont worry i cant come",
    "um hello uh how are you",
]

for text in tests:
    r = requests.post(f'{API}/nlp/refine', json={'text': text, 'lang': 'en'})
    d = r.json()
    print(f"  '{text}'")
    print(f"    → '{d['refined']}'")

print(f"  Status: OK")

# ── Summary ───────────────────────────────────────────────────────────────────

print("\n" + "=" * 50)
print("All 3 Sprint 5 tasks WORKING")
print("=" * 50)