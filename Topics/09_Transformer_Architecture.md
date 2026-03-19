# Transformer Architecture – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Self-attention | softmax(QK^T/√d_k) × V; weighted sum of values |
| Multi-head | Multiple attention heads; different patterns |
| Encoder | Bidirectional; context for each token |
| Decoder | Causal (masked); autoregressive generation |
| Positional encoding | Adds position info; attention is permutation-invariant |
| GPT vs BERT | Decoder-only vs encoder-only; generation vs understanding |

---

## Top 55 Interview Q&A – Transformer Architecture

Q1: Why "Attention Is All You Need"?
> "The 2017 paper showed that self-attention alone—without RNNs or CNNs—could achieve state-of-the-art. Attention captures long-range dependencies in one step; RNNs need many steps. Fully parallelizable; no recurrence. Replaced the encoder-decoder RNN with transformer blocks."

Q2: What is self-attention?
> "Each token attends to all tokens (including itself) and computes a weighted sum of their values. Weights come from query-key similarity: softmax(QK^T / √d_k). Q: what am I looking for? K: what do I contain? V: what do I output? Lets each position aggregate information from the whole sequence."

Q3: What are Q, K, V and where do they come from?
> "Query, Key, Value. All are linear projections of the same input: Q = XW_Q, K = XW_K, V = XW_V. Learned matrices. Q and K determine attention weights (relevance); V is what gets summed. Same input, different roles."

Q4: Why divide by √d_k in attention?
> "Dot products of high-dim vectors can be large; softmax then saturates (near 0 or 1), causing tiny gradients. Scaling by √d_k keeps values in a range where softmax has usable gradients. d_k is the key dimension."

Q5: What is multi-head attention?
> "Run multiple attention mechanisms in parallel—each with its own Q, K, V projections. Each head can learn different patterns (local, long-range, syntactic, semantic). Outputs are concatenated and projected. Standard: 8 or 16 heads; d_model / num_heads = d_k per head."

Q6: Why multi-head instead of one big head?
> "Different heads specialize—one might capture syntax, another coreference, another long-range. Increases representational capacity. Analogous to different filters in CNNs. Empirically improves performance."

Q7: What is the encoder and what does it output?
> "Encoder processes the full input bidirectionally—each token sees all others. Stack of self-attention + FFN layers with residual and layer norm. Output: contextualized representations for each input token. Used as keys/values for decoder cross-attention in seq2seq."

Q8: What is the decoder and how does it differ?
> "Decoder is autoregressive—each position sees only past tokens. Uses masked self-attention (causal mask) so it can't peek at the future. Also has cross-attention to encoder output. Outputs one token at a time. GPT is decoder-only (no encoder, no cross-attention)."

Q9: What is masked (causal) attention?
> "During attention, we mask out future positions—set their attention weights to -∞ before softmax, so they become 0. Position i can only attend to positions 1..i. Enables autoregressive training: predict next token given previous. Without it, the model would cheat by seeing the answer."

Q10: What is cross-attention?
> "Decoder queries (Q) come from decoder; keys and values (K, V) come from encoder output. Decoder 'asks' the encoder for relevant context at each step. Used in seq2seq (translation, summarization). GPT doesn't have cross-attention—decoder-only."

Q11: Why positional encoding?
> "Self-attention is permutation-invariant—reordering tokens gives the same result. We need to inject position information. Add a positional encoding (sinusoidal or learned) to the input embeddings. Model then knows where each token is in the sequence."

Q12: Sinusoidal vs learned positional encoding?
> "Sinusoidal: fixed sin/cos of position; no extra parameters; generalizes to longer sequences than seen in training. Learned: embedding for each position; more parameters; limited to max length. Many modern models use learned; some use rotary (RoPE) for better length generalization."

Q13: What is the Feed-Forward Network (FFN)?
> "Two linear layers with ReLU in between: FFN(x) = W_2 ReLU(W_1 x). Applied independently to each position (position-wise). Inner dimension often 4× d_model. Adds non-linearity and capacity. Same structure in encoder and decoder."

Q14: What are residual connections?
> "Add the sublayer input to its output: output = LayerNorm(x + Sublayer(x)). Enables gradient flow in deep networks; provides a shortcut. Without residual, gradients can vanish in deep stacks. Standard in transformers."

Q15: Pre-norm vs post-norm?
> "Pre-norm: LayerNorm before the sublayer (x + Sublayer(LayerNorm(x))). Post-norm: after (LayerNorm(x + Sublayer(x))). Pre-norm is often more stable for very deep models; used in GPT-2, LLaMA. Post-norm was in the original Transformer."

Q16: What is LayerNorm?
> "Normalize across the feature dimension for each token: zero mean, unit variance. Stabilizes training; used in each sublayer. Different from BatchNorm—LayerNorm is per sample, per token; BatchNorm is across batch and spatial."

Q17: GPT vs BERT architecture?
> "GPT: decoder-only; causal self-attention; trained with next-token prediction. BERT: encoder-only; bidirectional self-attention; trained with MLM and NSP. GPT for generation; BERT for understanding and classification. Different pretraining objectives and use cases."

Q18: When use GPT-style vs BERT-style?
> "Use BERT (or encoder) when you need bidirectional context—classification, NER, QA where you see the full input. Use GPT (or decoder) when you generate—completion, dialogue, summarization. Encoder-decoder (T5) when you have distinct input and output (translation)."

Q19: What is autoregressive generation?
> "Generate one token at a time; each new token conditions on all previous. For each step: feed current sequence to model, get logits for next token, sample or argmax, append, repeat. Slow for long sequences—can't parallelize generation. KV-cache speeds up by reusing past keys/values."

Q20: What is KV-cache?
> "When generating, we reuse key and value computations for previous tokens. Store K, V for each layer and past tokens; only compute for the new token. Reduces computation from O(n²) to O(n) per step. Essential for efficient inference."

Q21: What is encoder-decoder (seq2seq) architecture?
> "Encoder processes input; decoder generates output, attending to encoder. Used for translation, summarization, Q&A. Examples: original Transformer, T5, BART. Decoder has self-attention (causal), cross-attention (to encoder), and FFN."

Q22: What is T5?
> "Text-to-Text Transfer Transformer. Encoder-decoder; all tasks as text-to-text (e.g. 'translate X to Y'). Unified framework. Uses relative position (relative position encodings). Base model for many fine-tuned variants."

Q23: What is BART?
> "Denoising autoencoder: corrupt text (mask, delete, permute), learn to reconstruct. Encoder-decoder. Good for generation and understanding. Used for summarization, translation, and as a general-purpose seq2seq backbone."

Q24: What is attention visualization?
> "Plot attention weights—which tokens attend to which. Helps interpret model behavior (e.g. pronoun resolution, long-range dependency). Can be noisy; individual heads may not be human-interpretable. Used for debugging and analysis."

Q25: What is the computational complexity of self-attention?
> "O(n²) in sequence length—each of n positions attends to n positions. Bottleneck for long sequences. Linear attention and sparse attention (Longformer, BigBird) reduce this for long contexts."

Q26: How do Longformer and BigBird handle long sequences?
> "Sparse attention: each token attends to a subset—local window plus global tokens. Reduces complexity from O(n²) to O(n). Longformer: sliding window + global attention. BigBird: random + window + global. Enable 4K–16K+ token contexts."

Q27: What is flash attention?
> "Optimized attention implementation: reduces memory and speeds up computation via tiling and recomputation. Avoids materializing full n×n attention matrix. Used in training and inference for long sequences. FlashAttention-2 is faster."

Q28: What is rotary position embedding (RoPE)?
> "Encodes position by rotating the query and key vectors in pairs of dimensions. Relative position is encoded in the rotation angle. Used in LLaMA, GPT-NeoX. Better length extrapolation—model generalizes to longer sequences than trained on."

Q29: What is ALiBi (Attention with Linear Biases)?
> "Adds position-dependent bias to attention scores instead of adding to embeddings. Linear in distance: closer tokens get less penalty. No learned position embeddings. Good length extrapolation. Used in BLOOM."

Q30: What is GQA (Grouped Query Attention)?
> "Multiple query heads share the same key/value heads. Reduces KV-cache size and memory. E.g. 32 query heads, 8 key-value heads. Used in LLaMA-2, PaLM. Trade-off: slight quality loss for significant memory savings."

Q31: What is MQA (Multi-Query Attention)?
> "All query heads share one key and value head. Extreme form of GQA. Further reduces KV-cache. Used in PaLM for inference efficiency. GQA is a middle ground between MHA and MQA."

Q32: What is SwiGLU activation?
> "Variant of GLU: SwiGLU(x) = Swish(xW) ⊙ (xV). Used in FFN instead of ReLU. PaLM, LLaMA use it. Often improves performance. Two linear layers instead of one before the gating."

Q33: What is RMSNorm?
> "Root Mean Square Layer Normalization. Simpler than LayerNorm—no mean subtraction, just scale by RMS. Used in LLaMA. Fewer operations; similar stability. Normalize by sqrt(mean(x^2))."

Q34: What is layer stacking and why so many?
> "Stack 12–96+ layers for more capacity. Deeper = more representational power. Residual connections and pre-norm allow training. Different layers may capture different levels—early: syntax, late: semantics."

Q35: What is the difference between transformer and BERT?
> "Transformer is the architecture (encoder-decoder). BERT uses only the encoder part, with bidirectional attention. BERT is pretrained with MLM and NSP; fine-tuned for downstream tasks. No decoder, no generation."

Q36: What is MLM (Masked Language Modeling)?
> "Mask 15% of tokens; model predicts them from context. Forces bidirectional understanding. BERT's main pretraining task. Variants: whole word masking, span masking (SpanBERT)."

Q37: What is next-token prediction?
> "Given tokens 1..t, predict token t+1. GPT's pretraining objective. Causal; autoregressive. Simpler than MLM but unidirectional. Strong for generation; BERT stronger for understanding with bidirectional context."

Q38: What is prefix LM vs causal LM?
> "Causal LM: only past tokens visible (GPT). Prefix LM: part of the sequence is fully visible (prefix), then causal for the rest. Used in T5, some chatbots. Distinction matters for fine-tuning and prompting."

Q39: How does the transformer handle variable length?
> "Padding to max length in batch; use attention mask to ignore padding. Or pack sequences. Position encodings work for any length (sinusoidal) or up to max (learned). For very long sequences, use sparse attention or chunking."

Q40: What is the attention mask?
> "Binary or additive mask: 0 (or 0) for positions to attend to, -∞ (or large negative) for positions to ignore. Used for: padding (ignore padding tokens), causal (mask future), and custom (e.g. sparse patterns)."

Q41: What is beam search?
> "Decoding strategy: keep top-k candidates at each step; expand each; keep best k overall. k is beam width. Finds higher-probability sequences than greedy but slower. Used in translation, summarization. For open-ended generation, sampling is often preferred."

Q42: What is temperature in sampling?
> "Scales logits before softmax: logits / temperature. Low temp: sharper distribution, more deterministic. High temp: flatter, more random. Temp=0: greedy. Temp=1: unmodified. Use low for factual, high for creative."

Q43: What is top-p (nucleus) sampling?
> "Sample from smallest set of tokens whose cumulative probability ≥ p. Filters out low-probability tail. More stable than top-k. Often combined with temperature. p=1.0: no filtering."

Q44: How do you reduce hallucinations in generation?
> "Ground with RAG; lower temperature; use constrained decoding (e.g. schema); instruct model to say 'I don't know'; verify outputs; fine-tune with RLHF or DPO. No single fix; combine approaches."

Q45: What is encoder-decoder for conditional generation?
> "Condition on input (encoder output); generate output (decoder). Cross-attention passes encoder context to decoder. Used when input and output are different (translation, summarization). Decoder-only can do this with concatenation but encoder-decoder is designed for it."

Q46: What is the difference between transformer and RNN?
> "Transformer: parallel over sequence; attention for long-range; O(n²) attention. RNN: sequential; hidden state carries info; O(n) per step but long-range can vanish. Transformers dominate for most NLP; RNNs still used in some streaming/low-latency cases."

Q47: What is the difference between transformer and CNN?
> "CNN: local receptive fields; hierarchical; good for images. Transformer: global attention; no inherent locality. Vision transformers (ViT) apply transformers to images by treating patches as tokens. Hybrids exist (Conv + Transformer)."

Q48: What is a vision transformer (ViT)?
> "Split image into patches; treat each patch as a token. Linear projection to embedding; add positional encoding. Standard transformer encoder. Pretrained with classification or self-supervised (e.g. MAE). Competitive with CNNs for vision."

Q49: What is the decoder-only trend?
> "Models like GPT, LLaMA, PaLM use decoder-only. Single architecture for pretraining and fine-tuning; simpler. With enough scale, decoder-only matches or beats encoder-decoder for many tasks. Encoder-decoder still used when bidirectional context is critical."

Q50: How does the transformer scale with model size?
> "More parameters (layers, d_model, heads) generally improves performance. Scaling laws: loss decreases predictably with compute and data. Large models need more data and compute. Diminishing returns; need to balance cost and quality."

Q51: What is instruction tuning?
> "Fine-tune on (instruction, response) pairs. Model learns to follow instructions. Applied after pretraining. Creates models like InstructGPT, LLaMA-2-Chat. Improves zero-shot task performance and safety."

Q52: What is RLHF?
> "Reinforcement Learning from Human Feedback. Train a reward model on human preferences; use RL (e.g. PPO) to maximize reward. Aligns model output with human preferences. Used in ChatGPT, Claude. Improves helpfulness and reduces harmful output."

Q53: What is DPO (Direct Preference Optimization)?
> "Alternative to RLHF. Trains directly on preference pairs without a separate reward model or RL. Simpler; often matches RLHF quality. Loss encourages higher probability for preferred vs rejected responses."

Q54: What is LoRA in the context of transformers?
> "Low-Rank Adaptation. Freeze base model; add small trainable matrices (low-rank) in attention layers. Efficient fine-tuning—few parameters, less memory. Used for task adaptation, instruction tuning. Mergeable for inference."

Q55: How would you design a transformer for a new modality?
> "Define tokens (e.g. patches for images, frames for video). Create embedding and optional modality-specific encoder. Add positional encoding. Use standard transformer blocks. Pretrain with appropriate objective (MLM, contrastive, etc.). Consider cross-modal attention if multiple modalities."

---

## Key Talking Points

- Self-attention: Q, K, V; softmax(QK^T/√d_k) × V.
- Multi-head for different patterns; residual and LayerNorm for stability.
- Encoder: bidirectional; Decoder: causal + cross-attention.
- GPT decoder-only; BERT encoder-only.
- Position encoding; KV-cache for fast generation.
- Scaling: more layers, d_model; sparse attention for long sequences.
