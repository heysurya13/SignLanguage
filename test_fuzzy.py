import requests

tests = ["helo", "thnks", "plz", "freind", "goobye"]
for word in tests:
    r = requests.post('http://127.0.0.1:5001/api/fuzzy_correct', json={'text': word, 'lang': 'en'})
    d = r.json()
    print(f"'{word}' -> '{d['corrected']}' (confidence: {d['confidence']})")

print()
r = requests.post('http://127.0.0.1:5001/api/suggest', json={'text': 'helo', 'lang': 'en', 'top_k': 3})
print('Suggestions for helo:', r.json()['suggestions'])

print()
r = requests.post('http://127.0.0.1:5001/api/fuzzy_correct', json={'text': 'helo my freind thnks', 'lang': 'en'})
d = r.json()
print(f"Sentence: '{d['original']}' -> '{d['corrected']}'")
