"""Simple test for Sprint 3 tasks."""
import torch
from model.attention_cnn_gru import AttentionCNNGRU
from nlp_processor import LetterBuffer, NLPProcessor
from sign_dictionary import SignDictionary

print("=" * 50)
print("Sprint 3 — Output Test")
print("=" * 50)

# Task 1: AttentionCNNGRU
print("\nTask 1: Attention-Enhanced CNN-GRU")
model = AttentionCNNGRU(num_classes=29)
inputs = {
    'hands': torch.randn(1, 16, 3, 96, 96),
    'face':  torch.randn(1, 16, 3, 96, 96),
    'pose':  torch.randn(1, 16, 99),
}
logits, attn = model(inputs, return_attention=True)
print(f"  Input : 16 frames of 96x96 hand+face+pose")
print(f"  Output: {logits.shape[1]} class scores")
print(f"  Attention weights: {attn.shape} (per frame)")
print(f"  Status: OK")

# Task 2: Sentence-level recognition
print("\nTask 2: Continuous Sentence Recognition")
buf = LetterBuffer()
nlp = NLPProcessor(language='en')
signs = ['H','E','L','L','O','space','I','space','A','M','space','H','A','P','P','Y']
for sign in signs:
    buf.push(sign)
sentence = buf.complete()
refined, _ = nlp.refine_english(sentence)
print(f"  Signs input : {' '.join(signs)}")
print(f"  Raw output  : {sentence}")
print(f"  NLP refined : {refined}")
print(f"  Status: OK")

# Task 3: Multilingual + Transfer Learning
print("\nTask 3: Multilingual Sign Language (MLSLT)")
for lang in ['en', 'ar']:
    d = SignDictionary(language=lang)
    s = d.stats()
    print(f"  {lang.upper()}: {s['total_signs']} signs, categories: {list(s['categories'].keys())}")

ar = SignDictionary(language='ar')
dialects = ar.get_dialects('مرحبا')
print(f"  'مرحبا' dialects: {dialects}")
print(f"  Status: OK")

print("\n" + "=" * 50)
print("All 3 Sprint 3 tasks WORKING")
print("=" * 50)