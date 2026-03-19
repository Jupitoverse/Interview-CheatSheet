# Building SLM From Scratch – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| SLM vs LLM | Smaller (100M–1B) vs larger; efficient vs capable |
| BPE | Subword tokenizer; handles OOV |
| LoRA | Low-rank adapters; freeze base |
| QLoRA | Quantized base + LoRA; low memory |
| Causal LM | Next-token cross-entropy |
| Decoder-only | GPT-style; causal attention |

---

## Top 50 Interview Q&A – Building SLM From Scratch

Q1: What is an SLM?
> "Small Language Model. Typically 100M–1B parameters. Faster, cheaper than LLMs. Good for narrow tasks, edge deployment, or when you control the full stack. Examples: Phi, TinyLlama, SmolLM."

Q2: SLM vs LLM?
> "SLM: smaller, faster, cheaper, deployable on consumer hardware. LLM: more capable, general-purpose, needs cloud or large GPU. Use SLM when task is narrow or resources limited."

Q3: What are the steps to build an SLM?
> "1. Data: curate, clean, deduplicate. 2. Tokenizer: train BPE/WordPiece. 3. Architecture: GPT-style decoder. 4. Pretraining: causal LM loss, AdamW. 5. Fine-tuning: instruction tuning, LoRA. 6. Evaluation: perplexity, downstream tasks."

Q4: What data do you need?
> "Millions to billions of tokens. Quality > quantity—clean, deduplicate, filter toxic. Sources: web, books, code, domain-specific. Diversity matters. Typical: 1B+ tokens for decent SLM."

Q5: Why deduplicate?
> "Near-duplicates cause memorization; hurt generalization. Use exact or fuzzy dedup (minhash, simhash). Improves validation performance. Critical for web data."

Q6: What is the tokenizer and how do you train it?
> "BPE or WordPiece. Use tokenizers (HuggingFace) or sentencepiece. Train on sample of corpus. Vocab size: 32K–50K typical. Subword handles OOV. Save vocab and merges."

Q7: Why BPE?
> "Subword; merges frequent pairs. Handles rare and OOV words. Compact vocab. Efficient. Standard for LLMs/SLMs. Alternative: WordPiece, Unigram."

Q8: What architecture for SLM?
> "GPT-style: decoder-only, causal self-attention. Config: n_layer (e.g. 12–24), n_head (12–16), d_model (768–1024), d_ff (4× d_model). Smaller than LLM. Same structure as GPT-2/LLaMA."

Q9: What is the config (hyperparams) for SLM?
> "n_layer, n_head, d_model, d_ff, vocab_size, max_position_embeddings. Example 124M: 12 layers, 12 heads, 768 dim, 3072 ff, 50K vocab. Scale down from reference (GPT-2 small, LLaMA 7B config)."

Q10: What loss function for pretraining?
> "Cross-entropy for next-token prediction. Causal LM: predict token t given 1..t-1. Autoregressive. Standard for decoder-only. Sum over sequence; mean or sum for batch."

Q11: What optimizer for training?
> "AdamW. Weight decay (0.01–0.1). Beta1=0.9, Beta2=0.999. Gradient clipping (1.0). Learning rate: 1e-4 to 3e-4 with warmup + decay."

Q12: What is gradient clipping?
> "Limit gradient norm. Clip by value or by norm. Prevents exploding gradients. Essential for transformer training. Typical max_norm: 1.0."

Q13: What learning rate schedule?
> "Warmup: linear or cosine for first 1–5% of steps. Then: cosine decay, linear decay, or constant. Warmup stabilizes early training. Decay helps convergence."

Q14: What is instruction tuning?
> "Fine-tune on (instruction, output) pairs. Model learns to follow instructions. After pretraining. Data: alpaca, sharegpt, or custom. Format: system + user + assistant."

Q15: What is LoRA?
> "Low-Rank Adaptation. Freeze base model; add small trainable matrices (low-rank) in attention. Few parameters; efficient. Merge for inference. Good for domain adaptation, instruction tuning."

Q16: What is QLoRA?
> "Quantize base model to 4-bit; LoRA on top. Train on consumer GPU (e.g. 24GB). Minimal quality loss. Uses bitsandbytes. Enables fine-tuning large models on limited hardware."

Q17: LoRA vs full fine-tuning?
> "LoRA: fewer params, less memory, faster. Full: more adaptation, needs more data and compute. Use LoRA for efficiency; full when you have resources and need max performance."

Q18: What is pretraining vs fine-tuning?
> "Pretraining: next-token prediction on large corpus; learns language. Fine-tuning: task-specific (classification, instruction); adapts. Pretrain from scratch or use existing base; then fine-tune."

Q19: What hardware do you need?
> "Pretraining 1B: multiple A100s or equivalent; days to weeks. Fine-tuning with LoRA: single A100 or 3090. QLoRA: 24GB GPU. Cloud or on-prem. Estimate: ~1–2GB GPU mem per 1B params for inference."

Q20: What is the training loop?
> "For each batch: forward pass, compute loss (cross-entropy), backward pass, optimizer step, clip gradients. Log loss; validate periodically. Checkpoint best model. Typical: millions of steps for pretraining."

Q21: What is mixed precision training?
> "FP16 for most ops; FP32 for loss scaling. 2× faster, less memory. Use torch.cuda.amp or similar. Gradient scaling prevents underflow. Standard for modern training."

Q22: What is gradient accumulation?
> "Accumulate gradients over multiple batches; update every N steps. Simulates larger batch size with limited memory. Effective_batch = batch_size × accum_steps."

Q23: How do you evaluate during pretraining?
> "Validation perplexity. Lower = better. Downstream: zero-shot or fine-tune on benchmarks (classification, QA). Monitor for overfitting; early stop if val loss rises."

Q24: What is perplexity?
> "exp(average cross-entropy). How well model predicts. Lower = better. Perplexity 10 ≈ model is 'uncertain' among 10 tokens on average. Standard LM metric."

Q25: What is the difference between training from scratch and continuing pretraining?
> "Scratch: random init; full pretrain. Continue: start from existing checkpoint; adapt to new domain/data. Continue is faster; scratch gives full control. Use continue for domain adaptation."

Q26: What is domain adaptation?
> "Adapt model to specific domain (medical, legal, code). Continue pretraining or fine-tune on domain data. Improves performance on domain tasks. Less data needed than full pretrain."

Q27: What is the role of the data pipeline?
> "Load raw text; tokenize; create sequences; batch; pad or pack. Efficient loading (datasets, dataloader). Shuffle; distributed sampling if multi-GPU. Pre-tokenize for speed."

Q28: What is sequence length for pretraining?
> "Max context (e.g. 512, 1024, 2048). Longer = more context, more memory. Pack sequences to avoid padding waste. Or: variable length with packing."

Q29: What is packing?
> "Concatenate short sequences; separate with EOS. Avoid padding; use full context. More efficient. Need to mask loss on padding if any."

Q30: How do you handle distributed training?
> "DataParallel or DistributedDataParallel. Shard data across GPUs. All-reduce gradients. Sync batch norm if used. Consider DeepSpeed, FSDP for large models."

Q31: What is FSDP?
> "Fully Sharded Data Parallelism. Shards model params, grads, optimizer state across GPUs. Reduces memory per GPU. Enables training larger models. PyTorch native."

Q32: What is DeepSpeed?
> "Microsoft library for efficient training. ZeRO optimizer (shard optimizer state). Mixed precision. Offload to CPU. Reduces memory; speeds up. Integrates with Hugging Face."

Q33: What is the role of the vocab?
> "Maps tokens to ids. Same for training and inference. Special tokens: PAD, EOS, BOS, UNK. Size affects embedding params. Load from tokenizer."

Q34: What is positional encoding?
> "Add position info to embeddings. Absolute: sinusoidal or learned. Relative: RoPE, ALiBi. Decoder-only uses causal mask. Critical—attention is permutation-invariant without it."

Q35: What is the attention mask?
> "Causal: lower triangular; can't see future. Padding: mask pad tokens. Combine for training. 1 = attend, 0 = mask. -inf or 0 in scores before softmax."

Q36: What is layer normalization?
> "Normalize activations. Pre-norm (before sublayer) or post-norm. Used in each transformer block. Stabilizes training. RMSNorm in LLaMA."

Q37: What is the feed-forward network?
> "Two linear layers with activation (ReLU, SwiGLU). FFN(x) = W2 * act(W1 * x). Inner dim often 4× d_model. Position-wise—same for each position."

Q38: What is the role of residual connections?
> "Add input to output. Enables gradient flow. Prevents vanishing gradient. Standard in each sublayer: x + Sublayer(x)."

Q39: How do you initialize weights?
> "Xavier or Kaiming. Small init for stability. Usually handled by framework. Custom for special layers. Critical for deep networks."

Q40: What is the difference between training and inference?
> "Training: forward, loss, backward, update. Inference: forward only; no gradients. Use model.eval(); torch.no_grad(). KV-cache for efficient generation. Batch size 1 for autoregressive gen."

Q41: What is KV-cache?
> "Cache key and value for previous tokens during generation. Reuse; only compute for new token. Reduces compute from O(n²) to O(n) per step. Essential for fast generation."

Q42: What is speculative decoding?
> "Small draft model proposes tokens; large model verifies. Accept or reject. Speeds up generation. Use when draft is often correct."

Q43: What is quantization?
> "Reduce precision: FP32 → INT8, INT4. Shrinks model; faster inference. GGUF, GPTQ, AWQ. Quality trade-off. Use for deployment."

Q44: What is the difference between pretraining and instruction tuning data?
> "Pretraining: raw text; next-token. Instruction: (instruction, output) pairs; supervised. Different format. Instruction data is smaller, curated. After pretraining."

Q45: What is DPO (Direct Preference Optimization)?
> "Fine-tune on preference pairs (chosen vs rejected). No separate reward model. Simpler than RLHF. Improves alignment. Use after SFT for chat models."

Q46: What is SFT?
> "Supervised Fine-Tuning. Train on (input, output) pairs. Standard for instruction tuning. Cross-entropy loss. Can use LoRA or full."

Q47: What is alignment?
> "Make model helpful, harmless, honest. Methods: RLHF, DPO, Constitutional AI. Reduces harmful output. Important for deployment."

Q48: How do you deploy an SLM?
> "Export to format (ONNX, GGUF). Use vLLM, Ollama, or TGI for serving. Quantize for smaller footprint. API or embedding. Monitor latency, throughput."

Q49: What is vLLM?
> "Fast inference engine. PagedAttention for memory efficiency. High throughput. Support for many models. Alternative: TGI, Ollama."

Q50: How would you scope an SLM project?
> "Define: task, data, resources. Start small (124M). Validate on downstream task. Scale up if needed. Consider: fine-tune existing vs train from scratch. Balance cost and capability."

---

## Key Talking Points

- Steps: data → tokenizer → architecture → pretrain → fine-tune.
- BPE tokenizer; causal LM loss; AdamW; gradient clipping.
- LoRA/QLoRA for efficient fine-tuning.
- Instruction tuning after pretraining.
- Evaluate: perplexity, downstream tasks.
