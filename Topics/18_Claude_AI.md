# Claude AI – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Vendor | Anthropic |
| Opus vs Sonnet vs Haiku | Best vs balanced vs fast/cheap |
| Long context | 200K tokens |
| Constitutional AI | Helpful, harmless, honest |
| Tool use | Function calling; agents |

---

## Top 50 Interview Q&A – Claude AI

Q1: Who makes Claude?
> "Anthropic. AI safety company. Founded by former OpenAI. Mission: build safe, beneficial AI. Claude is their flagship LLM family."

Q2: What are the Claude model tiers?
> "Opus: most capable; complex reasoning, long docs. Sonnet: balanced capability and speed; general use. Haiku: fast, cheap; simple tasks, high volume. Choose by task complexity and cost."

Q3: When to use Opus?
> "Complex reasoning, long documents, nuanced analysis. When quality matters most. Higher cost. Use for difficult tasks, final review, high-stakes output."

Q4: When to use Sonnet?
> "General purpose. Balance of capability and speed. Default for many applications. Good for coding, analysis, agents. Cost-effective for most tasks."

Q5: When to use Haiku?
> "Simple tasks: classification, short Q&A, extraction. High volume. Low latency. Cost-sensitive. When Sonnet is overkill."

Q6: What is Claude's long context?
> "200K tokens (Claude 3). Handle long documents, codebases. Summarization, analysis of full docs. Compare to GPT-4 128K. Enables new use cases."

Q7: What is Constitutional AI?
> "Anthropic's alignment approach. Principles: helpful, harmless, honest. Iterative refinement during training. Reduces harmful output. Part of Claude's safety focus."

Q8: Claude vs GPT-4?
> "Claude: strong on safety, long context, analysis, code. GPT-4: broad ecosystem, plugins, function calling. Both capable; choose by use case, pricing, compliance needs."

Q9: What are Claude's strengths?
> "Long context (200K). Strong reasoning and analysis. Code generation and review. Safety (Constitutional AI). Instruction following. Tool/function calling. Vision (multimodal)."

Q10: What is extended thinking (Claude 3.5)?
> "Step-by-step reasoning before answering. More thorough on complex problems. Optional; use for math, logic, planning. Increases latency; improves quality."

Q11: Does Claude support tool/function calling?
> "Yes. Native function calling. Define tools with name, description, parameters. Claude returns tool_calls; you execute; pass back. Same pattern as OpenAI. Enables agents."

Q12: Does Claude support vision?
> "Yes. Multimodal—accept images. Document understanding, diagrams, screenshots. Combine with text. Use for visual QA, OCR, analysis."

Q13: What is the Claude API?
> "REST API. anthropic.Anthropic() client. messages.create() with model, messages, max_tokens. Similar to OpenAI. Streaming, tools, system prompt. SDK for Python, JS."

Q14: How do you use the API?
> "client.messages.create(model='claude-3-5-sonnet-...', max_tokens=1024, messages=[{role, content}]). Optional: tools, system. Response: content, stop_reason. Stream for token-by-token."

Q15: What is the system prompt in Claude?
> "First message with role 'system'. Sets behavior, constraints, persona. Recommended for instructions. Max length varies by model."

Q16: Does Claude stream?
> "Yes. Pass stream=True. Iterate over events. Handle: content_block_delta for tokens, message_stop for done. Same pattern as OpenAI."

Q17: What is Claude's rate limit?
> "Tokens per minute (TPM), requests per minute (RPM). Varies by tier and model. Check dashboard. Implement retry with backoff. Queue if high volume."

Q18: What is Claude's pricing model?
> "Per token (input and output). Output usually more expensive. Tiered by model (Opus > Sonnet > Haiku). Check anthropic.com/pricing."

Q19: Does Claude support JSON mode?
> "Yes. Instruct in system or user prompt. Or use tool/function for structured output. Reliable for APIs."

Q20: What is the max output length?
> "max_tokens parameter. Typically 4096–8192 default; can request more for some models. Context window limits total input+output."

Q21: How do you handle errors?
> "Rate limit: retry with backoff. API errors: check status, message. Invalid request: validate params. Timeout: increase or stream. Log for debugging."

Q22: Does Claude have a playground?
> "Yes. Console at console.anthropic.com. Test prompts, compare models. Useful for prototyping."

Q23: What is Claude's update cadence?
> "Regular model updates. Version in model name (e.g. claude-3-5-sonnet-20241022). Pin version for production; test before upgrading."

Q24: Does Claude support embeddings?
> "Anthropic has embedding models. Separate from chat. Or use third-party (OpenAI, Cohere) with Claude for chat. Check latest docs."

Q25: How does Claude handle harmful requests?
> "Refuses or redirects. Constitutional AI training. Refusal messages. For legitimate edge cases, rephrase or provide context. Don't try to jailbreak."

Q26: What is Claude's coding capability?
> "Strong. Code generation, review, refactoring. Supports many languages. Extended thinking helps with complex problems. Used in Cursor, etc."

Q27: Claude for agents?
> "Yes. Tool calling. ReAct-style. LangChain/LangGraph support. Use for agentic workflows. Sonnet or Opus for complex planning."

Q28: Claude for RAG?
> "Yes. Pass retrieved context in prompt. Long context helps with many chunks. Good instruction following for 'use only context.'"

Q29: Claude for summarization?
> "Strong. Long context for full docs. Extended thinking for complex summarization. Sonnet or Opus for long, nuanced docs."

Q30: Claude for analysis?
> "Good at reasoning, comparison, extraction. Use for document analysis, data interpretation. Extended thinking for multi-step."

Q31: How do you evaluate Claude output?
> "Human review. Automated: format validation, length. LLM-as-judge for quality. A/B test vs baseline. Task-specific metrics."

Q32: Does Claude have a fine-tuning API?
> "Check current docs. Anthropic has explored fine-tuning. Often use prompting or RAG instead. Or fine-tune open models for full control."

Q33: What is Claude Instant?
> "Faster, cheaper variant. Legacy name; Haiku is current equivalent. For simple, high-volume tasks."

Q34: What is Claude for Work?
> "Enterprise product. Compliance, SSO, data residency. Contact sales. Different from API for developers."

Q35: How do you secure API keys?
> "Environment variables. Never commit. Rotate periodically. Use separate keys per environment. Vault or secrets manager in production."

Q36: Does Claude support batch API?
> "Check docs. Batch for async, cost-effective processing. Similar to OpenAI batch. Use for non-real-time workloads."

Q37: What is the difference between Claude 3 and 3.5?
> "3.5: improved reasoning, extended thinking, better code. Incremental upgrade. 3.5 Sonnet is current default for many."

Q38: How do you debug Claude responses?
> "Log prompts and responses. Use console for experimentation. Check token usage. Vary temperature. Test edge cases."

Q39: Does Claude support function calling with multiple tools?
> "Yes. Pass list of tools. Claude chooses which to call and with what args. Can call multiple in one turn. Standard agent pattern."

Q40: What is the prompt format?
> "Messages: [{role: 'user'|'assistant'|'system', content: ...}]. System optional. Content: string or array of blocks (text, image). Alternating roles."

Q41: How do you pass images?
> "Content block: {type: 'image', source: {type: 'base64', media_type: 'image/jpeg', data: base64}}. Or URL if supported. Multimodal input."

Q42: What is Claude's context window?
> "200K tokens for Claude 3. Total input + output. Plan prompts accordingly. Long docs fit; generation counts against limit."

Q43: How do you reduce token usage?
> "Shorter prompts. Summarize context. Use Haiku for simple steps. Cache repeated context. Trim conversation history."

Q44: What is the difference between Claude and open models?
> "Claude: API; managed; proprietary. Open (LLaMA, etc.): self-host; full control; no API cost. Trade-off: ease vs control and cost."

Q45: When would you choose Claude over OpenAI?
> "Long context (200K). Strong reasoning/analysis. Preference for Anthropic's safety approach. Pricing. Ecosystem (e.g. Bedrock). Evaluate per use case."

Q46: How do you implement fallback?
> "Try Claude; on error or timeout, fallback to OpenAI or local. Or: try smaller model first; upgrade if needed. Design for resilience."

Q47: Does Claude support streaming for tool calls?
> "Streaming returns tokens. Tool calls come in content blocks. Buffer until complete; execute; continue. Same as OpenAI pattern."

Q48: What is Claude's availability?
> "Check status page. Multi-region. SLA for enterprise. General availability for API."

Q49: How do you cite Claude in a project?
> "Follow Anthropic's terms. Acknowledge in docs. For products, check commercial terms."

Q50: What is the future of Claude?
> "More capable models. Longer context. Better tool use. Multimodal. Enterprise features. Part of broader AI landscape. Follow Anthropic announcements."

---

## Key Talking Points

- Anthropic; Opus, Sonnet, Haiku.
- Long context (200K); Constitutional AI.
- Tool calling, vision, streaming.
- Strong on code, analysis, safety.
- API: messages.create; similar to OpenAI.
