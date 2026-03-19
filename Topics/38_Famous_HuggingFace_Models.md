# Famous Hugging Face Models – Interview Guide

---

## Quick Reference (Models AI Engineers Should Know)

| Category | Models | Use |
|----------|--------|-----|
| **Embeddings** | sentence-transformers/all-MiniLM-L6-v2 | Fast, 384-dim; prototyping |
| | sentence-transformers/all-mpnet-base-v2 | Better quality; 768-dim |
| | BAAI/bge-base-en-v1.5 | Strong retrieval; 768-dim |
| | intfloat/e5-base-v2 | Query/passage; add prefix |
| **LLM** | meta-llama/Llama-3-8B | General; instruction |
| | mistralai/Mistral-7B-v0.1 | Efficient; 7B |
| | microsoft/Phi-3-mini-4k-instruct | SLM; 3.8B |
| | Qwen/Qwen2-7B-Instruct | Multilingual |
| **NER/Token** | dslim/bert-base-NER | Named entity |
| | xlm-roberta-base | Multilingual NER |
| **Classification** | distilbert-base-uncased-finetuned-sst-2 | Sentiment |
| | facebook/bart-large-mnli | Zero-shot classification |
| **Summarization** | facebook/bart-large-cnn | Summarization |
| **Question Answering** | deepset/roberta-base-squad2 | Extractive QA |
| **Image** | google/vit-base-patch16-224 | Vision transformer |
| | openai/clip-vit-base-patch32 | Multimodal; image-text |

---

## Embedding Models

### sentence-transformers/all-MiniLM-L6-v2
- 384 dims; fast; good for prototyping.
- Max seq ~256 tokens.

### BAAI/bge-base-en-v1.5
- 768 dims; strong on MTEB.
- Add "Represent this sentence: " for query.

### intfloat/e5-base-v2
- 768 dims; add "query: " or "passage: " prefix.
- Strong for retrieval.

---

## LLM Models (via Transformers)

- meta-llama/Llama-3-8B-Instruct
- mistralai/Mistral-7B-Instruct-v0.2
- microsoft/Phi-3-mini-4k-instruct
- Qwen/Qwen2-7B-Instruct

---

## Task-Specific

| Task | Model |
|------|-------|
| NER | dslim/bert-base-NER |
| Sentiment | distilbert-base-uncased-finetuned-sst-2 |
| Zero-shot | facebook/bart-large-mnli |
| Summarization | facebook/bart-large-cnn |
| QA | deepset/roberta-base-squad2 |
| Vision | google/vit-base-patch16-224 |
| CLIP | openai/clip-vit-base-patch32 |

---

## Top 20 Interview Q&A

Q1: Hugging Face models you've used?
> "sentence-transformers for embeddings (all-MiniLM, bge-base). BERT for NER. distilbert for sentiment. Llama/Mistral for generation via transformers."

Q2: Best embedding model for RAG?
> "all-MiniLM for speed; bge-base or e5-base for quality. OpenAI/Cohere if API is OK."

Q3: What is BGE?
> "BAAI General Embedding. Strong retrieval; add instruction prefix for query. bge-base-en-v1.5 widely used."

Q4: E5 prefix?
> "Add 'query: ' for query, 'passage: ' for documents. Model expects this for best retrieval."

Q5: from_pretrained?
> "Load model from HuggingFace Hub. Caches locally. Model and tokenizer loaded separately."

Q6: Pipeline?
> "High-level API: pipeline('text-classification', model='...'). Handles tokenizer, model, post-processing."

Q7: AutoModel vs BertModel?
> "AutoModel infers architecture from config. BertModel is BERT-specific. Prefer Auto for flexibility."

Q8: How fine-tune on HuggingFace?
> "Trainer API; load model, tokenizer, dataset; TrainingArguments; trainer.train(). Use PEFT for LoRA."

Q9: dslim/bert-base-NER?
> "BERT fine-tuned for NER. Returns entity spans and labels (PER, ORG, LOC, etc.)."

Q10: BART-large-mnli?
> "Zero-shot classification. Hypothesis and premise; returns entailment/neutral/contradiction. Use for NLI-based zero-shot."

Q11: CLIP?
> "Contrastive image-text. Encode image and text to same space. For image search, captioning, zero-shot image classification."

Q12: ViT?
> "Vision Transformer. Patch-based image encoding. google/vit-base-patch16-224 common."

Q13: How choose model for task?
> "Check HuggingFace model hub; task tags; leaderboards (e.g. MTEB for embeddings). Consider size, language, license."

Q14: Model Hub?
> "HuggingFace hosts models, datasets, Spaces. Browse by task; download with from_pretrained."

Q15: Datasets library?
> "load_dataset('squad'), etc. Lazy loading; map for preprocessing. Many datasets on Hub."

Q16: PEFT/LoRA on HuggingFace?
> "from peft import get_peft_model, LoraConfig. Wrap base model; train only adapters. Saves memory."

Q17: Tokenizers?
> "AutoTokenizer.from_pretrained. BPE, WordPiece. encode/decode; handle truncation, padding."

Q18: Save and push to Hub?
> "model.save_pretrained('./local'); model.push_to_hub('username/model-name'). Same for tokenizer."

Q19: Optimize inference?
> "torch.compile; better-transformer; static cache; quantization (bitsandbytes). Or use vLLM, TGI for serving."

Q20: Community models vs official?
> "Official (e.g. meta-llama) from org. Community are fine-tunes or variants. Check downloads, reviews, license."

---

## Key Talking Points

- Embeddings: all-MiniLM, bge-base, e5-base.
- LLM: Llama, Mistral, Phi, Qwen via transformers.
- NER: bert-base-NER. Sentiment: distilbert-sst2.
- Pipeline for quick tasks; Trainer for fine-tuning.
- PEFT for LoRA; push_to_hub for sharing.
