
# ─────────────────────────── Levenshtein Distance ────────────────────────────

def levenshtein_distance(s1, s2):
    """Compute edit distance between two strings."""
    s1, s2 = s1.lower(), s2.lower()
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # delete
                    dp[i][j - 1],      # insert
                    dp[i - 1][j - 1],  # replace
                )
    return dp[m][n]


def similarity_score(s1, s2):
    """Return similarity as 0.0–1.0 (1.0 = identical)."""
    if not s1 and not s2:
        return 1.0
    max_len = max(len(s1), len(s2))
    if max_len == 0:
        return 1.0
    return 1.0 - levenshtein_distance(s1, s2) / max_len


# ─────────────────────────── Vocabulary Dictionaries ─────────────────────────

# English ASL vocabulary with synonyms
ENGLISH_VOCAB = {
    # Greetings
    "hello": ["hi", "hey", "greetings", "howdy"],
    "goodbye": ["bye", "farewell", "see you", "later"],
    "please": ["pls", "plz", "kindly"],
    "thank you": ["thanks", "ty", "thank u", "cheers"],
    "sorry": ["apologies", "excuse me", "pardon", "my bad"],
    "yes": ["yeah", "yep", "yup", "correct", "right", "ok"],
    "no": ["nope", "nah", "negative", "not"],

    # Common words
    "help": ["assist", "aid", "support"],
    "water": ["drink", "h2o"],
    "food": ["eat", "meal", "hungry"],
    "home": ["house", "place"],
    "name": ["called", "known as"],
    "love": ["like", "adore", "care"],
    "friend": ["buddy", "pal", "mate"],
    "understand": ["get it", "comprehend", "follow"],
    "repeat": ["again", "once more", "say again"],
    "slow": ["slower", "slowly"],
    "fast": ["quick", "quickly", "faster"],
    "good": ["great", "fine", "well", "nice"],
    "bad": ["poor", "terrible", "awful"],

    # ASL alphabet labels (as predicted by model)
    "del": ["delete", "backspace", "remove"],
    "nothing": ["none", "empty", "blank", "null"],
    "space": ["gap", "separator", " "],
}

# Arabic sign language vocabulary with synonyms (ArSL)
ARABIC_VOCAB = {
    # Greetings
    "مرحبا": ["أهلا", "السلام عليكم", "هلا"],
    "وداعا": ["مع السلامة", "إلى اللقاء"],
    "شكرا": ["شكرا جزيلا", "ممنون", "متشكر"],
    "من فضلك": ["لو سمحت", "أرجوك"],
    "آسف": ["معذرة", "عفوا", "أنا آسف"],
    "نعم": ["أيوه", "صحيح", "تمام", "موافق"],
    "لا": ["كلا", "ليس"],

    # Common words
    "مساعدة": ["ساعدني", "عون"],
    "ماء": ["شرب", "مياه"],
    "طعام": ["أكل", "غذاء", "جائع"],
    "منزل": ["بيت", "دار"],
    "اسم": ["يدعى", "يسمى"],
    "حب": ["أحب", "أعشق"],
    "صديق": ["رفيق", "زميل"],
    "فهم": ["استوعب", "أدرك"],
    "كرر": ["مرة أخرى", "أعد"],
    "بطيء": ["ببطء", "آهستة"],
    "سريع": ["بسرعة", "عجيل"],
    "جيد": ["ممتاز", "حسن", "كويس"],
    "سيء": ["رديء", "سيء جدا"],
}

# Combined vocabulary by language
VOCABULARY = {
    "en": ENGLISH_VOCAB,
    "ar": ARABIC_VOCAB,
}


# ─────────────────────────── Fuzzy Matcher ───────────────────────────────────

class FuzzyMatcher:

    def __init__(self, language="en", threshold=0.7):
        
        self.language = language
        self.threshold = threshold
        self.vocab = VOCABULARY.get(language, ENGLISH_VOCAB)

        # Build flat lookup: synonym → canonical word
        self.synonym_map = {}
        for canonical, synonyms in self.vocab.items():
            self.synonym_map[canonical.lower()] = canonical
            for syn in synonyms:
                self.synonym_map[syn.lower()] = canonical

        self.all_terms = list(self.synonym_map.keys())

    def correct(self, text):
        
        text = text.strip()
        text_lower = text.lower()

        # Exact match first
        if text_lower in self.synonym_map:
            canonical = self.synonym_map[text_lower]
            return {
                "original": text,
                "corrected": canonical,
                "confidence": 1.0,
                "matched": True,
            }

        # Fuzzy match
        best_term = None
        best_score = 0.0

        for term in self.all_terms:
            score = similarity_score(text_lower, term)
            if score > best_score:
                best_score = score
                best_term = term

        if best_score >= self.threshold and best_term:
            canonical = self.synonym_map[best_term]
            return {
                "original": text,
                "corrected": canonical,
                "confidence": round(best_score, 3),
                "matched": True,
            }

        # No match found — return original
        return {
            "original": text,
            "corrected": text,
            "confidence": 0.0,
            "matched": False,
        }

    def correct_sentence(self, sentence):
        
        words = sentence.strip().split()
        corrections = []
        corrected_words = []

        for word in words:
            result = self.correct(word)
            corrections.append(result)
            corrected_words.append(result["corrected"])

        corrected_sentence = " ".join(corrected_words)
        any_corrected = any(c["matched"] and c["corrected"] != c["original"]
                            for c in corrections)

        return {
            "original": sentence,
            "corrected": corrected_sentence,
            "corrections": corrections,
            "any_corrected": any_corrected,
        }

    def get_suggestions(self, text, top_k=3):
        """
        Return top-k closest matches for a given input.

        Returns:
            list of dicts with 'term' and 'score'
        """
        text_lower = text.lower().strip()
        scored = [
            {"term": self.synonym_map[t], "score": round(similarity_score(text_lower, t), 3)}
            for t in self.all_terms
        ]
        scored.sort(key=lambda x: x["score"], reverse=True)

        # Deduplicate by canonical term
        seen = set()
        unique = []
        for item in scored:
            if item["term"] not in seen:
                seen.add(item["term"])
                unique.append(item)
            if len(unique) >= top_k:
                break

        return unique


# ─────────────────────────── Quick test ──────────────────────────────────────

if __name__ == "__main__":
    print("=== English Fuzzy Matcher ===")
    en = FuzzyMatcher(language="en", threshold=0.6)

    tests = ["helo", "thnks", "plz", "hlp", "goobye", "freind"]
    for word in tests:
        result = en.correct(word)
        print(f"  '{word}' → '{result['corrected']}' (confidence: {result['confidence']})")

    print("\nSentence correction:")
    result = en.correct_sentence("helo my freind thnks for hlp")
    print(f"  Original:  {result['original']}")
    print(f"  Corrected: {result['corrected']}")

    print("\n=== Arabic Fuzzy Matcher ===")
    ar = FuzzyMatcher(language="ar", threshold=0.6)
    result = ar.correct("شكرا")
    print(f"  'شكرا' → '{result['corrected']}' (confidence: {result['confidence']})")