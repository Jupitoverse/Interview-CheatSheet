# PyTorch – Detailed Interview Guide

---

## 1. Tensors

- `torch.tensor()`, `torch.zeros()`, `torch.ones()`
- `.to("cuda")` – move to GPU
- `requires_grad=True` – track for autograd

**Q: requires_grad?**  
A: Track ops for gradient; needed for training.

**Q: .to("cuda")?**  
A: Move tensor/model to GPU.

---

## 2. Autograd

- `loss.backward()` – compute gradients
- `optimizer.step()` – update weights
- `optimizer.zero_grad()` – clear gradients before next backward

**Q: Why zero_grad?**  
A: Gradients accumulate; must zero before each backward.

**Q: .detach()?**  
A: Stop gradient flow; use for evaluation, logging.

---

## 3. nn.Module

```python
class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.l1 = nn.Linear(10, 20)
    def forward(self, x):
        return self.l1(x)
```

**Q: forward vs __call__?**  
A: __call__ calls forward; use model(x) not model.forward(x).

---

## 4. Training Loop

```python
for x, y in loader:
    optimizer.zero_grad()
    out = model(x)
    loss = criterion(out, y)
    loss.backward()
    optimizer.step()
```

**Q: model.train() vs model.eval()?**  
A: train() = dropout, batchnorm in train mode; eval() = inference mode.

---

## 5. DataLoader & Dataset

- `Dataset`: __len__, __getitem__
- `DataLoader`: batch, shuffle, num_workers

**Q: num_workers?**  
A: Parallel data loading; multiple processes.

---

## 6. PyTorch vs TensorFlow

| | PyTorch | TensorFlow |
|---|---------|------------|
| Graph | Dynamic (define-by-run) | Static (TF1) or eager (TF2) |
| Research | Dominant | Also used |
| Production | Growing | Established |

**Q: PyTorch vs TensorFlow?**  
A: PyTorch = dynamic, research; TF = production, TF Serving.

---

## 7. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | requires_grad? | Track for gradients |
| 2 | zero_grad? | Clear gradients before backward |
| 3 | .detach()? | Stop gradient flow |
| 4 | train() vs eval()? | Dropout/batchnorm mode |
| 5 | DataLoader? | Batch, shuffle, num_workers |
| 6 | backward? | Compute gradients |
| 7 | nn.Module? | Base class; parameters; forward |
| 8 | PyTorch vs TF? | Dynamic vs static; research vs prod |
| 9 | .to("cuda")? | Move to GPU |
| 10 | criterion? | Loss function (CrossEntropy, MSE) |
