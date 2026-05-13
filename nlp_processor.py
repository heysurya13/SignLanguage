
import re


# ─────────────────────────── Letter Buffer → Word Builder ─────────────────────

class LetterBuffer:

    def __init__(self):
        self.buffer = []
        self.words  = []

    def push(self, sign):
        """Push a sign label into the buffer."""
        sign = sign.strip()

        if sign == 'space':
            self._flush()
        elif sign == 'del':
            if self.buffer:
                self.buffer.pop()
        elif sign == 'nothing':
            pass  # idle — ignore
        else:
            self.buffer.append(sign)

    def _flush(self):
        if self.buffer:
            word = ''.join(self.buffer)
            self.words.append(word)
            self.buffer = []

    def get_sentence(self):
        """Return current sentence including pending buffer."""
        all_words = self.words[:]
        if self.buffer:
            all_words.append(''.join(self.buffer))
        return ' '.join(all_words)

    def complete(self):
        """Flush buffer and return final sentence."""
        self._flush()
        sentence = ' '.join(self.words)
        self.words  = []
        self.buffer = []
        return sentence

    def reset(self):
        self.buffer = []
        self.words  = []


# ─────────────────────────── Grammar Rules ───────────────────────────────────

# Common contractions and expansions
CONTRACTIONS = {
    "im":    "I'm",
    "dont":  "don't",
    "cant":  "can't",
    "wont":  "won't",
    "its":   "it's",
    "thats": "that's",
    "ive":   "I've",
    "ill":   "I'll",
    "youre": "you're",
    "theyre":"they're",
    "isnt":  "isn't",
    "arent": "aren't",
    "wasnt": "wasn't",
    "didnt": "didn't",
    "hasnt": "hasn't",
    "havent":"haven't",
    "wouldnt":"wouldn't",
    "couldnt":"couldn't",
    "shouldnt":"shouldn't",
}

# Words that should always be capitalised
ALWAYS_CAPS = {"i", "monday", "tuesday", "wednesday", "thursday", "friday",
               "saturday", "sunday", "january", "february", "march", "april",
               "may", "june", "july", "august", "september", "october",
               "november", "december"}

# Filler / noise words to optionally strip
FILLER_WORDS = {"um", "uh", "er", "hmm", "like"}

# Simple subject–verb agreement patterns
SUBJECT_VERB = {
    r"\bi goes\b":   "I go",
    r"\bi goes\b":   "I go",
    r"\bhe go\b":    "he goes",
    r"\bshe go\b":   "she goes",
    r"\bit go\b":    "it goes",
    r"\bhe have\b":  "he has",
    r"\bshe have\b": "she has",
    r"\bi is\b":     "I am",
    r"\bi are\b":    "I am",
    r"\byou is\b":   "you are",
    r"\bthey is\b":  "they are",
}

# Arabic grammar patterns (simple rules)
ARABIC_GRAMMAR = {
    "انا هو":  "أنا",
    "انا هي":  "أنا",
    "هو هو":   "هو",
}


# ─────────────────────────── NLP Processor ───────────────────────────────────

class NLPProcessor:
    """
    Refines raw sign-to-text output into grammatically correct sentences.
    Supports English and Arabic.
    """

    def __init__(self, language="en", strip_fillers=True):
        self.language      = language
        self.strip_fillers = strip_fillers

    # ── English pipeline ──────────────────────────────────────────────────────

    def _capitalise(self, text):
        """Capitalise first letter of sentence and proper nouns."""
        if not text:
            return text

        words = text.split()
        result = []
        for i, word in enumerate(words):
            lower = word.lower()
            if i == 0:
                result.append(word.capitalize())
            elif lower in ALWAYS_CAPS:
                result.append(word.capitalize())
            else:
                result.append(word)
        return ' '.join(result)

    def _expand_contractions(self, text):
        """Expand shorthand to proper contractions."""
        words = text.split()
        result = []
        for word in words:
            clean = word.lower().strip(".,!?")
            result.append(CONTRACTIONS.get(clean, word))
        return ' '.join(result)

    def _fix_subject_verb(self, text):
        """Apply simple subject–verb agreement fixes."""
        lower = text.lower()
        for pattern, replacement in SUBJECT_VERB.items():
            lower = re.sub(pattern, replacement, lower, flags=re.IGNORECASE)
        # Restore original capitalisation of first word
        if text and text[0].isupper():
            lower = lower[0].upper() + lower[1:]
        return lower

    def _add_punctuation(self, text):
        """Add a full stop if sentence has none."""
        text = text.strip()
        if text and text[-1] not in '.!?':
            text += '.'
        return text

    def _strip_fillers(self, text):
        """Remove common filler words."""
        words = [w for w in text.split() if w.lower() not in FILLER_WORDS]
        return ' '.join(words)

    def _clean_spaces(self, text):
        """Remove double spaces and trim."""
        return re.sub(r'\s+', ' ', text).strip()

    def refine_english(self, text):
        """Full English NLP pipeline."""
        if not text:
            return text

        steps = {}
        current = text

        if self.strip_fillers:
            current = self._strip_fillers(current)
            steps['strip_fillers'] = current

        current = self._expand_contractions(current)
        steps['contractions'] = current

        current = self._fix_subject_verb(current)
        steps['subject_verb'] = current

        current = self._capitalise(current)
        steps['capitalised'] = current

        current = self._add_punctuation(current)
        steps['punctuation'] = current

        current = self._clean_spaces(current)
        steps['final'] = current

        return current, steps

    # ── Arabic pipeline ───────────────────────────────────────────────────────

    def _fix_arabic_grammar(self, text):
        """Apply simple Arabic grammar corrections."""
        for wrong, correct in ARABIC_GRAMMAR.items():
            text = text.replace(wrong, correct)
        return text

    def _arabic_punctuation(self, text):
        """Add Arabic full stop if missing."""
        text = text.strip()
        if text and text[-1] not in '.!?،':
            text += '.'
        return text

    def refine_arabic(self, text):
        """Full Arabic NLP pipeline."""
        if not text:
            return text, {}

        steps = {}
        current = text

        current = self._fix_arabic_grammar(current)
        steps['grammar'] = current

        current = self._arabic_punctuation(current)
        steps['punctuation'] = current

        current = self._clean_spaces(current)
        steps['final'] = current

        return current, steps

    # ── Unified entry point ───────────────────────────────────────────────────

    def refine(self, text):
        """
        Refine text based on configured language.

        Returns:
            dict with 'original', 'refined', 'steps', 'language'
        """
        if self.language == 'ar':
            refined, steps = self.refine_arabic(text)
        else:
            refined, steps = self.refine_english(text)

        return {
            'original': text,
            'refined':  refined,
            'steps':    steps,
            'language': self.language,
            'changed':  text.strip() != refined.strip(),
        }

    def process_sign_sequence(self, sign_labels):
        """
        Convert a list of sign labels to a refined sentence.

        Args:
            sign_labels: list of strings e.g. ['H','E','L','L','O','space','W','O','R','L','D']

        Returns:
            dict with 'raw', 'sentence', 'refined'
        """
        buf = LetterBuffer()
        for label in sign_labels:
            buf.push(label)
        raw_sentence = buf.complete()
        result = self.refine(raw_sentence)

        return {
            'raw':      raw_sentence,
            'sentence': result['refined'],
            'refined':  result,
        }


# ─────────────────────────── Quick test ──────────────────────────────────────

if __name__ == "__main__":
    print("=== English NLP Pipeline ===")
    nlp = NLPProcessor(language="en")

    tests = [
        "im going to the store",
        "he go to school",
        "i are happy today",
        "she have a dog",
        "dont worry i cant come",
        "um hello uh how are you",
    ]

    for text in tests:
        refined, steps = nlp.refine_english(text)
        print(f"\n  Input:   '{text}'")
        print(f"  Output:  '{refined}'")

    print("\n=== Sign Sequence → Sentence ===")
    signs = ['H','E','L','L','O','space','I','space','A','M','space','H','A','P','P','Y']
    result = nlp.process_sign_sequence(signs)
    print(f"  Signs:    {signs}")
    print(f"  Raw:      '{result['raw']}'")
    print(f"  Refined:  '{result['sentence']}'")

    print("\n=== Arabic NLP Pipeline ===")
    nlp_ar = NLPProcessor(language="ar")
    result = nlp_ar.refine("انا هو ذاهب إلى المدرسة")
    print(f"  Input:   '{result['original']}'")
    print(f"  Output:  '{result['refined']}'")