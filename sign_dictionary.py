"""
Sprint 5 — Task 2: Multilingual Sign Language Data Dictionary
Supports English (ASL) and Arabic (ArSL) with regional dialect variations.
"""

import json
from pathlib import Path


# ─────────────────────────── English ASL Dictionary ──────────────────────────

ASL_DICTIONARY = {
    # Format:
    # "sign_label": {
    #     "word": canonical English word,
    #     "definition": meaning,
    #     "synonyms": other accepted words,
    #     "dialects": regional variations,
    #     "category": topic group,
    #     "difficulty": beginner / intermediate / advanced
    # }

    "A": {
        "word": "A",
        "definition": "Letter A in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "A", "UK": "A", "Australia": "A"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "B": {
        "word": "B",
        "definition": "Letter B in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "B", "UK": "B", "Australia": "B"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "C": {
        "word": "C",
        "definition": "Letter C in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "C", "UK": "C", "Australia": "C"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "D": {
        "word": "D",
        "definition": "Letter D in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "D", "UK": "D", "Australia": "D"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "E": {
        "word": "E",
        "definition": "Letter E in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "E", "UK": "E", "Australia": "E"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "F": {
        "word": "F",
        "definition": "Letter F in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "F", "UK": "F", "Australia": "F"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "G": {
        "word": "G",
        "definition": "Letter G in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "G", "UK": "G", "Australia": "G"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "H": {
        "word": "H",
        "definition": "Letter H in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "H", "UK": "H", "Australia": "H"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "I": {
        "word": "I",
        "definition": "Letter I in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "I", "UK": "I", "Australia": "I"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "J": {
        "word": "J",
        "definition": "Letter J in ASL alphabet — involves motion",
        "synonyms": [],
        "dialects": {"US": "J", "UK": "J", "Australia": "J"},
        "category": "alphabet",
        "difficulty": "intermediate",
    },
    "K": {
        "word": "K",
        "definition": "Letter K in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "K", "UK": "K", "Australia": "K"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "L": {
        "word": "L",
        "definition": "Letter L in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "L", "UK": "L", "Australia": "L"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "M": {
        "word": "M",
        "definition": "Letter M in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "M", "UK": "M", "Australia": "M"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "N": {
        "word": "N",
        "definition": "Letter N in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "N", "UK": "N", "Australia": "N"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "O": {
        "word": "O",
        "definition": "Letter O in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "O", "UK": "O", "Australia": "O"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "P": {
        "word": "P",
        "definition": "Letter P in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "P", "UK": "P", "Australia": "P"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "Q": {
        "word": "Q",
        "definition": "Letter Q in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "Q", "UK": "Q", "Australia": "Q"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "R": {
        "word": "R",
        "definition": "Letter R in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "R", "UK": "R", "Australia": "R"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "S": {
        "word": "S",
        "definition": "Letter S in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "S", "UK": "S", "Australia": "S"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "T": {
        "word": "T",
        "definition": "Letter T in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "T", "UK": "T", "Australia": "T"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "U": {
        "word": "U",
        "definition": "Letter U in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "U", "UK": "U", "Australia": "U"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "V": {
        "word": "V",
        "definition": "Letter V in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "V", "UK": "V", "Australia": "V"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "W": {
        "word": "W",
        "definition": "Letter W in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "W", "UK": "W", "Australia": "W"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "X": {
        "word": "X",
        "definition": "Letter X in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "X", "UK": "X", "Australia": "X"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "Y": {
        "word": "Y",
        "definition": "Letter Y in ASL alphabet",
        "synonyms": [],
        "dialects": {"US": "Y", "UK": "Y", "Australia": "Y"},
        "category": "alphabet",
        "difficulty": "beginner",
    },
    "Z": {
        "word": "Z",
        "definition": "Letter Z in ASL alphabet — involves motion",
        "synonyms": [],
        "dialects": {"US": "Z", "UK": "Z", "Australia": "Z"},
        "category": "alphabet",
        "difficulty": "intermediate",
    },
    "del": {
        "word": "delete",
        "definition": "Delete the last character",
        "synonyms": ["backspace", "remove", "erase"],
        "dialects": {"US": "delete", "UK": "delete"},
        "category": "control",
        "difficulty": "beginner",
    },
    "space": {
        "word": "space",
        "definition": "Word separator / space character",
        "synonyms": ["gap", "separator", "blank"],
        "dialects": {"US": "space", "UK": "space"},
        "category": "control",
        "difficulty": "beginner",
    },
    "nothing": {
        "word": "nothing",
        "definition": "No sign detected / neutral hand position",
        "synonyms": ["none", "empty", "null", "idle"],
        "dialects": {"US": "nothing", "UK": "nothing"},
        "category": "control",
        "difficulty": "beginner",
    },

    # Common words (fingerspelled or signed)
    "hello": {
        "word": "hello",
        "definition": "A greeting",
        "synonyms": ["hi", "hey", "greetings"],
        "dialects": {"US": "hello", "UK": "hello", "Australia": "g'day"},
        "category": "greeting",
        "difficulty": "beginner",
    },
    "goodbye": {
        "word": "goodbye",
        "definition": "A farewell",
        "synonyms": ["bye", "farewell", "see you"],
        "dialects": {"US": "goodbye", "UK": "cheerio", "Australia": "hooroo"},
        "category": "greeting",
        "difficulty": "beginner",
    },
    "please": {
        "word": "please",
        "definition": "Polite request word",
        "synonyms": ["kindly", "pls"],
        "dialects": {"US": "please", "UK": "please"},
        "category": "courtesy",
        "difficulty": "beginner",
    },
    "thank you": {
        "word": "thank you",
        "definition": "Expression of gratitude",
        "synonyms": ["thanks", "ty", "cheers"],
        "dialects": {"US": "thank you", "UK": "thank you", "Australia": "ta"},
        "category": "courtesy",
        "difficulty": "beginner",
    },
    "sorry": {
        "word": "sorry",
        "definition": "Expression of apology",
        "synonyms": ["apologies", "excuse me", "pardon"],
        "dialects": {"US": "sorry", "UK": "sorry"},
        "category": "courtesy",
        "difficulty": "beginner",
    },
    "help": {
        "word": "help",
        "definition": "Request for assistance",
        "synonyms": ["assist", "aid", "support"],
        "dialects": {"US": "help", "UK": "help"},
        "category": "emergency",
        "difficulty": "beginner",
    },
    "yes": {
        "word": "yes",
        "definition": "Affirmative response",
        "synonyms": ["yeah", "yep", "correct", "ok"],
        "dialects": {"US": "yes", "UK": "yes"},
        "category": "response",
        "difficulty": "beginner",
    },
    "no": {
        "word": "no",
        "definition": "Negative response",
        "synonyms": ["nope", "nah", "negative"],
        "dialects": {"US": "no", "UK": "no"},
        "category": "response",
        "difficulty": "beginner",
    },
}


# ─────────────────────────── Arabic ArSL Dictionary ──────────────────────────

ARSL_DICTIONARY = {
    "مرحبا": {
        "word": "مرحبا",
        "definition": "تحية — Hello",
        "synonyms": ["أهلا", "السلام عليكم", "هلا"],
        "dialects": {
            "Gulf":    "هلا",
            "Levant":  "أهلا",
            "Egypt":   "أهلين",
            "Morocco": "لا باس",
            "Yemen":   "مرحبا",
        },
        "category": "greeting",
        "difficulty": "beginner",
        "english": "hello",
    },
    "وداعا": {
        "word": "وداعا",
        "definition": "توديع — Goodbye",
        "synonyms": ["مع السلامة", "إلى اللقاء", "باي"],
        "dialects": {
            "Gulf":    "تصبح على خير",
            "Levant":  "مع السلامة",
            "Egypt":   "سلام",
            "Morocco": "بسلامة",
        },
        "category": "greeting",
        "difficulty": "beginner",
        "english": "goodbye",
    },
    "شكرا": {
        "word": "شكرا",
        "definition": "امتنان — Thank you",
        "synonyms": ["شكرا جزيلا", "ممنون", "متشكر", "مشكور"],
        "dialects": {
            "Gulf":    "مشكور",
            "Levant":  "شكرا",
            "Egypt":   "شكرا",
            "Morocco": "شكرا بزاف",
        },
        "category": "courtesy",
        "difficulty": "beginner",
        "english": "thank you",
    },
    "من فضلك": {
        "word": "من فضلك",
        "definition": "طلب مهذب — Please",
        "synonyms": ["لو سمحت", "أرجوك", "رجاء"],
        "dialects": {
            "Gulf":    "لو سمحت",
            "Levant":  "من فضلك",
            "Egypt":   "لو سمحت",
            "Morocco": "عافاك",
        },
        "category": "courtesy",
        "difficulty": "beginner",
        "english": "please",
    },
    "آسف": {
        "word": "آسف",
        "definition": "اعتذار — Sorry",
        "synonyms": ["معذرة", "عفوا", "أنا آسف"],
        "dialects": {
            "Gulf":    "آسف",
            "Levant":  "معذرة",
            "Egypt":   "آسف",
            "Morocco": "سماح",
        },
        "category": "courtesy",
        "difficulty": "beginner",
        "english": "sorry",
    },
    "نعم": {
        "word": "نعم",
        "definition": "موافقة — Yes",
        "synonyms": ["أيوه", "صحيح", "تمام", "موافق", "أجل"],
        "dialects": {
            "Gulf":    "أيه",
            "Levant":  "أيوا",
            "Egypt":   "أيوه",
            "Morocco": "إيه",
            "Yemen":   "أيه",
        },
        "category": "response",
        "difficulty": "beginner",
        "english": "yes",
    },
    "لا": {
        "word": "لا",
        "definition": "رفض — No",
        "synonyms": ["كلا", "ليس", "لأ"],
        "dialects": {
            "Gulf":    "لا",
            "Levant":  "لأ",
            "Egypt":   "لأ",
            "Morocco": "لا",
        },
        "category": "response",
        "difficulty": "beginner",
        "english": "no",
    },
    "مساعدة": {
        "word": "مساعدة",
        "definition": "طلب مساعدة — Help",
        "synonyms": ["ساعدني", "عون", "نجدة"],
        "dialects": {
            "Gulf":    "ساعدني",
            "Levant":  "مساعدة",
            "Egypt":   "الحقوني",
        },
        "category": "emergency",
        "difficulty": "beginner",
        "english": "help",
    },
    "ماء": {
        "word": "ماء",
        "definition": "ماء للشرب — Water",
        "synonyms": ["مياه", "شرب"],
        "dialects": {
            "Gulf":    "ماي",
            "Levant":  "مي",
            "Egypt":   "مية",
            "Morocco": "الما",
        },
        "category": "basic needs",
        "difficulty": "beginner",
        "english": "water",
    },
    "طعام": {
        "word": "طعام",
        "definition": "طعام / أكل — Food",
        "synonyms": ["أكل", "غذاء", "وجبة"],
        "dialects": {
            "Gulf":    "أكل",
            "Levant":  "أكل",
            "Egypt":   "أكل",
            "Morocco": "الماكلة",
        },
        "category": "basic needs",
        "difficulty": "beginner",
        "english": "food",
    },
}


# ─────────────────────────── Dictionary Manager ───────────────────────────────

class SignDictionary:
    """
    Multilingual sign language dictionary.
    Supports lookup, search, dialect resolution, and category filtering.
    """

    DICTS = {
        "en": ASL_DICTIONARY,
        "ar": ARSL_DICTIONARY,
    }

    def __init__(self, language="en"):
        self.language = language
        self.data = self.DICTS.get(language, ASL_DICTIONARY)

    def lookup(self, sign_label, dialect=None):
        """
        Look up a sign label and return its dictionary entry.

        Args:
            sign_label: the sign label (e.g. 'A', 'hello', 'مرحبا')
            dialect: optional region (e.g. 'Gulf', 'US', 'UK')

        Returns:
            dict with entry, or None if not found
        """
        entry = self.data.get(sign_label)
        if entry is None:
            # Try case-insensitive match for English
            for key, val in self.data.items():
                if key.lower() == sign_label.lower():
                    entry = val
                    break

        if entry is None:
            return None

        result = dict(entry)
        result['sign'] = sign_label

        # Resolve dialect variation
        if dialect and 'dialects' in entry:
            result['dialect_word'] = entry['dialects'].get(dialect, entry['word'])
        else:
            result['dialect_word'] = entry['word']

        return result

    def lookup_by_word(self, word):
        """Find sign entry by English/Arabic word (searches synonyms too)."""
        word_lower = word.lower().strip()
        results = []
        for sign, entry in self.data.items():
            if entry['word'].lower() == word_lower:
                results.append({**entry, 'sign': sign})
            elif word_lower in [s.lower() for s in entry.get('synonyms', [])]:
                results.append({**entry, 'sign': sign})
        return results

    def search(self, query):
        """Search signs by word, definition, or synonym."""
        query_lower = query.lower().strip()
        results = []
        for sign, entry in self.data.items():
            if (query_lower in entry['word'].lower()
                    or query_lower in entry.get('definition', '').lower()
                    or any(query_lower in s.lower() for s in entry.get('synonyms', []))):
                results.append({**entry, 'sign': sign})
        return results

    def get_by_category(self, category):
        """Return all signs in a given category."""
        return [
            {**entry, 'sign': sign}
            for sign, entry in self.data.items()
            if entry.get('category', '').lower() == category.lower()
        ]

    def get_categories(self):
        """Return all unique categories."""
        return list(set(e.get('category', '') for e in self.data.values()))

    def get_dialects(self, sign_label):
        """Return all dialect variations for a sign."""
        entry = self.data.get(sign_label)
        if not entry:
            return {}
        return entry.get('dialects', {})

    def translate_to_signs(self, text):
        """
        Convert a text sentence to a list of sign labels.
        Tries word lookup first, then falls back to letter-by-letter.
        """
        words = text.strip().split()
        sign_sequence = []

        for word in words:
            matches = self.lookup_by_word(word)
            if matches:
                sign_sequence.append({
                    'word': word,
                    'sign': matches[0]['sign'],
                    'method': 'word_lookup',
                })
            else:
                # Fingerspell letter by letter
                for char in word.upper():
                    if char.isalpha() and char in self.data:
                        sign_sequence.append({
                            'word': char,
                            'sign': char,
                            'method': 'fingerspell',
                        })
            # Add space between words
            sign_sequence.append({'word': ' ', 'sign': 'space', 'method': 'control'})

        return sign_sequence

    def all_signs(self):
        """Return all sign labels in the dictionary."""
        return list(self.data.keys())

    def stats(self):
        """Return dictionary statistics."""
        categories = {}
        for entry in self.data.values():
            cat = entry.get('category', 'unknown')
            categories[cat] = categories.get(cat, 0) + 1
        return {
            'total_signs': len(self.data),
            'language': self.language,
            'categories': categories,
        }


# ─────────────────────────── Quick test ──────────────────────────────────────

if __name__ == "__main__":
    print("=== English ASL Dictionary ===")
    en = SignDictionary(language="en")
    print(f"Stats: {en.stats()}")

    print("\nLookup 'A':")
    print(en.lookup('A'))

    print("\nLookup 'hello' with US dialect:")
    print(en.lookup('hello', dialect='US'))

    print("\nSearch 'greet':")
    for r in en.search('greet'):
        print(f"  {r['sign']} → {r['word']}")

    print("\nCategory 'greeting':")
    for r in en.get_by_category('greeting'):
        print(f"  {r['sign']} → {r['word']}")

    print("\nTranslate 'hello world' to signs:")
    for item in en.translate_to_signs('hello world'):
        print(f"  '{item['word']}' → {item['sign']} ({item['method']})")

    print("\n=== Arabic ArSL Dictionary ===")
    ar = SignDictionary(language="ar")
    print(f"Stats: {ar.stats()}")

    print("\nLookup 'مرحبا' with Gulf dialect:")
    entry = ar.lookup('مرحبا', dialect='Gulf')
    print(f"  Word: {entry['word']}, Dialect: {entry['dialect_word']}")

    print("\nAll dialect variations for 'نعم':")
    print(ar.get_dialects('نعم'))