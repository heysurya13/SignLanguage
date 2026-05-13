import base64
import requests
import cv2

img = cv2.imread('data/raw/asl_alphabet_train/asl_alphabet_train/A/A1.jpg')
_, buf = cv2.imencode('.jpg', img)
b64 = base64.b64encode(buf).decode()
resp = requests.post('http://127.0.0.1:5001/api/translate_sign', json={'image': b64})
print('Response:', resp.json())

for letter in ['B', 'C', 'K', 'Y']:
    img = cv2.imread(f'data/raw/asl_alphabet_train/asl_alphabet_train/{letter}/{letter}1.jpg')
    _, buf = cv2.imencode('.jpg', img)
    b64 = base64.b64encode(buf).decode()
    resp = requests.post('http://127.0.0.1:5001/api/translate_sign', json={'image': b64})
    print(f'Input: {letter} -> Response: {resp.json()}')