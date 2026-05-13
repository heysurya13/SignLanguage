import json, pickle, sys
import numpy as np
import torch
import torch.nn as nn
from pathlib import Path
from torch.optim import Adam

ROOT = Path("D:/Surya/signlanguage/signlanguage")
sys.path.insert(0, str(ROOT))
from model.gnn_asl import ASL_GNN

DATA_PKL = ROOT / "data" / "preprocessed_asl_200.pkl"
OUTPUT_DIR = ROOT / "checkpoints"
EPOCHS, LR = 30, 1e-3
DEVICE = torch.device("cpu")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Loading dataset...")
with open(DATA_PKL, "rb") as f:
    data = pickle.load(f)
graphs, labels, label_names = data["graphs"], data["labels"], data["label_names"]
num_classes = len(label_names)
print(f"Classes ({num_classes}): {label_names}")
print(f"Samples: {len(graphs)}")

idx = np.random.permutation(len(graphs))
split = int(0.8 * len(idx))
tr_idx, val_idx = idx[:split], idx[split:]

model = ASL_GNN(num_classes=num_classes).to(DEVICE)
opt = Adam(model.parameters(), lr=LR, weight_decay=1e-5)
crit = nn.CrossEntropyLoss()
best = 0.0

def fwd(g):
    nodes = torch.from_numpy(g["nodes"]).float().to(DEVICE)
    edges = torch.from_numpy(g["edges"]).long().to(DEVICE)
    nt = torch.from_numpy(np.array(g["node_types"])).long().to(DEVICE)
    return model(nodes, edges, nt)

for epoch in range(EPOCHS):
    model.train()
    tl, tc = 0.0, 0
    for si in tr_idx:
        lbl = torch.tensor([labels[si]], dtype=torch.long).to(DEVICE)
        opt.zero_grad()
        out = fwd(graphs[si]).unsqueeze(0)
        loss = crit(out, lbl)
        loss.backward()
        opt.step()
        tl += loss.item()
        tc += int(out.argmax(1).item() == labels[si])
    model.eval()
    vc = 0
    with torch.no_grad():
        for si in val_idx:
            if fwd(graphs[si]).unsqueeze(0).argmax(1).item() == labels[si]:
                vc += 1
    va = 100 * vc / len(val_idx)
    ta = 100 * tc / len(tr_idx)
    tag = " <- best" if va > best else ""
    print(f"Epoch {epoch+1:02d}/{EPOCHS}  train_acc={ta:.1f}%  val_acc={va:.1f}%{tag}")
    if va > best:
        best = va
        torch.save(model.state_dict(), OUTPUT_DIR / "gnn_best.pth")

torch.save(model.state_dict(), OUTPUT_DIR / "gnn_final.pth")
meta = {"num_classes": num_classes, "class_names": label_names, "label_names": label_names, "best_val_acc": best, "checkpoint": "checkpoints/gnn_best.pth"}
json.dump(meta, open(OUTPUT_DIR / "metadata.json", "w"), indent=2)
print(f"Done! Best val acc: {best:.1f}%")
