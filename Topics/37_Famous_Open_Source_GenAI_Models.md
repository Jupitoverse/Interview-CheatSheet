# Famous Open Source Gen AI Models – Interview Guide

---

## Quick Reference

| Model | Org | Size | Use |
|-------|-----|------|-----|
| LLaMA 3 | Meta | 8B–70B | General; instruction-tuned |
| Mistral 7B | Mistral AI | 7B | Efficient; strong for size |
| Mixtral | Mistral AI | 8x7B MoE | Sparse; high quality |
| Qwen 2 | Alibaba | 0.5B–72B | Multilingual; strong |
| Phi-3 | Microsoft | 3.8B | SLM; efficient |
| Gemma | Google | 2B–27B | Open weights |
| Codellama | Meta | 7B–34B | Code generation |
| Llama 3.2 | Meta | 1B–90B | Latest; vision variants |
| DeepSeek | DeepSeek | 7B–67B | Strong reasoning |
| OLMo | AI2 | 1B–7B | Fully open (data, code) |

---

## Per-Model One-Liners

### LLaMA 3 / 3.2 (Meta)
- Decoder-only; 8K–128K context.
- Variants: base, instruct, code.
- Open weights; commercial use with Meta license.

### Mistral 7B
- 7B params; efficient; strong benchmarks for size.
- Apache 2.0.
- Good for local/small deployments.

### Mixtral 8x7B
- Mixture of Experts; 8 experts, 7B each; ~13B active.
- Sparse activation; efficient for quality.
- Strong for coding, reasoning.

### Qwen 2 (Alibaba)
- 0.5B–72B; multilingual (incl. Chinese).
- Strong instruction following; long context.

### Phi-3 (Microsoft)
- 3.8B; "small language model" with strong performance.
- Runs on modest hardware; good for edge.

### Gemma (Google)
- 2B, 27B; open weights.
- Trained on same tech as Gemini.

### CodeLlama
- Specialized for code; 7B, 13B, 34B.
- Variants: base, instruct, Python.

### DeepSeek
- Strong reasoning; 7B, 67B.
- Competitive with larger models.

### OLMo (AI2)
- Fully open: data, training code, weights.
- 1B, 7B; research and transparency.

---

## Top 20 Interview Q&A

Q1: Name open-source LLMs you know.
> "LLaMA 3, Mistral 7B, Mixtral, Qwen 2, Phi-3, Gemma, CodeLlama, DeepSeek. LLaMA and Mistral are very widely used."

Q2: LLaMA vs GPT?
> "LLaMA is open weights; run on your infra. GPT is API-only. LLaMA for privacy, cost at scale, customization."

Q3: What is Mixtral?
> "Mistral's MoE model. 8 experts, 7B each; ~13B active per token. Sparse; efficient; strong quality."

Q4: What is a Mixture of Experts?
> "Multiple 'expert' sub-networks; router selects which to use per token. Sparse activation; fewer params used per token."

Q5: Phi-3 use case?
> "Small (3.8B); runs on consumer hardware. Good for edge, cost-sensitive apps, SLM benchmarks."

Q6: Qwen 2 strengths?
> "Multilingual, especially Chinese. Wide size range. Strong instruction following."

Q7: CodeLlama?
> "Meta's code-focused LLaMA. Base, instruct, Python variants. Good for code gen, completion."

Q8: Gemma?
> "Google's open weights. 2B, 27B. Same family as Gemini; lighter."

Q9: When choose open-source vs API?
> "Open: privacy, no API cost, customization, offline. API: no infra, best quality, fast iteration."

Q10: How run open-source LLMs?
> "Ollama (local), vLLM (serving), TGI (Hugging Face). Need GPU for larger models."

Q11: vLLM?
> "High-throughput LLM serving. PagedAttention; continuous batching. Used for production inference."

Q12: Ollama?
> "Local LLM runner. Simple CLI; pulls and runs models. Good for dev and desktop."

Q13: Quantization?
> "Reduce precision (e.g. 4-bit) to shrink model and memory. GPTQ, AWQ, GGUF. Enables running larger models on consumer GPU."

Q14: GGUF?
> "Format for quantized models. Used by llama.cpp, Ollama. Efficient loading and inference."

Q15: Fine-tuning open-source?
> "LoRA, QLoRA for efficiency. Full fine-tune for major changes. Use HuggingFace PEFT, Axolotl."

Q16: License considerations?
> "LLaMA: Meta license; commercial with attribution. Mistral: Apache 2.0. Qwen: varies. Check before commercial use."

Q17: Smallest useful open model?
> "Phi-3 3.8B, Qwen 0.5B, Gemma 2B. For simple tasks, 1B–3B can suffice."

Q18: DeepSeek?
> "Strong reasoning; 7B, 67B. Open weights; competitive with larger models."

Q19: OLMo significance?
> "Fully open: data, code, weights. From AI2; supports reproducibility research."

Q20: SLM trend?
> "Smaller models (Phi, Qwen 0.5B, Gemma 2B) for efficiency, edge, cost. Quality improving for size."

---

## Key Talking Points

- LLaMA, Mistral, Qwen: most cited open models.
- Mixtral: MoE; strong for size.
- Phi-3, Gemma 2B: SLMs for edge.
- Run via Ollama, vLLM, TGI.
- Quantization (4-bit) for consumer hardware.
