SignLanguage Video-Call — project scaffold

Overview
- Real-time sign↔text video-call app: three-channel fusion (hands, face, pose).
- Prototype stack chosen: React Native frontend + Python backend/model (PyTorch). On-device inference via ONNX/TFLite is planned.

Quick setup (Windows, Powershell)
1. Create virtualenv and activate:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run a quick environment check:

```powershell
python scripts\check_env.py
```

Files added
- `model/attention_cnn_gru.py`: PyTorch starter model (per-frame backbones, channel & temporal attention, GRU decoder).
- `requirements.txt`: Python deps for development.
- `scripts/check_env.py`: checks Python, torch, CUDA availability.
- `frontend/README.md`: notes to bootstrap React Native app.

Next steps
- Collect sample video data and extract keypoints with MediaPipe.
- Implement preprocessing pipeline in `data/` and start training small prototype.
