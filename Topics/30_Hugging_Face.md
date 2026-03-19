# Hugging Face – Detailed Interview Guide

---

## 1. Transformers

### 1.1 Loading Models
```python
from transformers import AutoModel, AutoTokenizer
model = AutoModel.from_pretrained("bert-base-uncased")
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
```

**Q: from_pretrained?**  
A: Load model/tokenizer from Hub; downloads; caches.

**Q: AutoModel vs BertModel?**  
A: AutoModel infers architecture from config; BertModel is specific.

### 1.2 Pipeline
```python
pipe = pipeline("text-classification", model="...")
result = pipe("Hello world")
```

**Q: Pipeline?**  
A: High-level API; handles tokenizer, model, post-processing.

### 1.3 Tasks
- text-classification, token-classification (NER)
- question-answering, summarization
- translation, text-generation

---

## 2. Datasets

- `load_dataset("squad")` – from Hub
- Lazy loading; map for processing
- `train_test_split()`

**Q: Datasets?**  
A: Load from Hub; lazy; map for preprocessing.

---

## 3. Hub

- Model, dataset, Space hosting
- Versioning; private/public
- `push_to_hub()`, `from_pretrained()`

---

## 4. PEFT (Parameter-Efficient Fine-Tuning)

- **LoRA**: Low-rank adapters
- **Prefix tuning**, **Adapters**
- `get_peft_model()`, `PeftModel`

**Q: PEFT?**  
A: Train few params; LoRA, adapters; efficient fine-tuning.

**Q: LoRA in HuggingFace?**  
A: `peft` library; get_peft_model; LoraConfig.

---

## 5. Training

- **Trainer**: High-level; handles loop, eval, logging
- **TrainingArguments**: epochs, lr, batch, etc.

```python
trainer = Trainer(model=model, args=args, train_dataset=ds)
trainer.train()
```

**Q: Trainer?**  
A: HuggingFace training loop; handles eval, logging, checkpointing.

---

## 6. Interview Q&A (Quick Reference)

| # | Question | Answer |
|---|----------|--------|
| 1 | from_pretrained? | Load from Hub; cache |
| 2 | Pipeline? | High-level; tokenizer + model + postprocess |
| 3 | AutoModel? | Infers architecture from config |
| 4 | PEFT? | LoRA, adapters; efficient fine-tuning |
| 5 | Trainer? | Training loop; eval, logging |
| 6 | load_dataset? | Load from Hub; lazy |
| 7 | Hub? | Models, datasets, Spaces |
| 8 | LoRA in HF? | peft; get_peft_model |
| 9 | Tasks? | Classification, NER, QA, generation |
| 10 | tokenizer? | Tokenize; encode/decode |
