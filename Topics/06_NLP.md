# NLP – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| BPE | Subword; merge frequent pairs; handles OOV |
| TF-IDF | TF × IDF; down-weights common terms |
| Word2Vec vs BERT | Static vs contextual embeddings |
| BIO | B=beginning, I=inside, O=outside (NER) |
| BLEU | N-gram precision for MT |
| ROUGE | Recall for summarization |
| Attention | Weighted sum; focus on relevant parts |

---

## Top 55 Interview Q&A – NLP

Q1: What is tokenization?
> "Splitting text into units (tokens) for the model. Types: word-level (split on spaces), subword (BPE, WordPiece), character. Subword balances vocab size and OOV handling—rare words split into known subwords."

Q2: What is BPE?
> "Byte Pair Encoding. Iteratively merge most frequent character pairs. Builds subword vocab. Handles OOV—any word can be represented. Used in GPT, RoBERTa. Vocab size typically 30K–50K."

Q3: BPE vs WordPiece?
> "Both are subword. BPE merges by frequency. WordPiece uses likelihood (similar to BPE with different scoring). WordPiece used in BERT. Slight algorithmic difference; both handle OOV well."

Q4: What is SentencePiece?
> "Language-agnostic tokenizer. Works without whitespace (e.g. Chinese, Japanese). Can train from raw text. Used in T5, ALBERT. Supports BPE and unigram. Handles any script."

Q5: Why subword over word-level?
> "Smaller vocab; handles rare and OOV words; shared morphology (prefixes, suffixes). Word-level: large vocab, OOV problem. Subword is standard for modern NLP."

Q6: What is the vocabulary size trade-off?
> "Larger vocab: fewer tokens per sentence, fewer merges, but more embedding parameters. Smaller: more tokens, more compact. Typical 30K–50K. Tune for your domain and model size."

Q7: What is Bag of Words (BoW)?
> "Count of each word in a document. Ignores order; creates sparse vector. Simple baseline. Limitations: no semantics, no order, OOV, high dimensionality for large vocab."

Q8: What is TF-IDF?
> "TF (term frequency) × IDF (inverse document frequency). IDF = log(N/df)—down-weights terms that appear in many docs. Captures importance. Better than raw BoW for retrieval and classification."

Q9: TF-IDF vs BoW?
> "TF-IDF down-weights common words (the, is) that appear everywhere. BoW treats all equally. TF-IDF gives higher weight to discriminative terms. Standard for classic text classification and search."

Q10: What is Word2Vec?
> "Learns word embeddings from co-occurrence. Skip-gram: predict context from word. CBOW: predict word from context. Produces static embeddings—one vector per word regardless of context. Fast to train."

Q11: What is GloVe?
> "Global Vectors. Uses global co-occurrence statistics. Factorizes co-occurrence matrix. Captures linear structure (e.g. king - man + woman ≈ queen). Static embeddings like Word2Vec."

Q12: Word2Vec vs BERT embeddings?
> "Word2Vec: static—'bank' has one vector. BERT: contextual—'bank' in 'river bank' vs 'bank account' gets different vectors. BERT uses full sentence context. BERT better for most tasks; Word2Vec for simple, fast baselines."

Q13: What is NER?
> "Named Entity Recognition. Identify entities: person, organization, location, date, etc. Output: spans or token tags (BIO). Used in info extraction, QA, search. Models: BERT-based, spaCy."

Q14: What is BIO tagging?
> "B: beginning of entity. I: inside (continuation). O: outside (non-entity). E.g. 'John Smith' → B-PER, I-PER. Enables multi-token entities. BILOU is variant (L=last, U=unit)."

Q15: What is span-based NER vs token-based?
> "Token-based: classify each token (BIO). Span-based: predict start/end positions or enumerate spans. Span-based can model overlapping entities; token-based is simpler and common."

Q16: What is sentiment analysis?
> "Classify text polarity: positive, negative, neutral. Or fine-grained (1–5 stars). Approaches: lexicon-based, ML (BERT fine-tuned). Use case: reviews, social monitoring, support tickets."

Q17: What is text classification?
> "Assign label to text: topic, intent, sentiment. Supervised. Models: Naive Bayes, SVM, BERT. Key: enough labeled data; balanced or handle imbalance."

Q18: What is seq2seq?
> "Sequence-to-sequence. Encoder summarizes input; decoder generates output token-by-token. Used for translation, summarization, Q&A. Original: RNN-based; modern: Transformer."

Q19: What is the encoder-decoder bottleneck?
> "Encoder compresses entire input into fixed-length vector. Long inputs lose information. Attention addresses this—decoder attends to all encoder positions, no single-vector bottleneck."

Q20: What is attention in seq2seq?
> "Decoder computes weights over encoder hidden states; weighted sum is context. Learns where to look. Enables long sequences; improves translation and summarization. Precursor to self-attention in Transformers."

Q21: What is machine translation?
> "Translate text between languages. Approach: seq2seq (Transformer). Metrics: BLEU, METEOR. Challenges: rare words, long-range, domain shift. Modern: large multilingual models (mT5, NLLB)."

Q22: What is BLEU?
> "Bilingual Evaluation Understudy. N-gram precision vs reference translation. Brevity penalty for short outputs. Common for MT. Limitations: doesn't capture meaning; multiple references help."

Q23: What is ROUGE?
> "Recall-Oriented Understudy for Gisting Evaluation. Recall of n-grams vs reference. ROUGE-1 (unigrams), ROUGE-L (longest common subsequence). Used for summarization. Complements BLEU (precision-focused)."

Q24: What is METEOR?
> "MT evaluation considering synonyms, stemming, word order. Aligns output to reference; uses stemming and synonymy. Often correlates better with human judgment than BLEU."

Q25: What is perplexity?
> "Exponent of cross-entropy loss. Measures how well the model predicts. Lower = better. Used for language model evaluation. Perplexity = exp(-1/N Σ log p(x_i))."

Q26: What is text summarization?
> "Condense text into shorter form. Extractive: select sentences. Abstractive: generate new text. Models: BART, T5, Pegasus. Metrics: ROUGE, BLEU, human eval."

Q27: Extractive vs abstractive summarization?
> "Extractive: select existing sentences; preserves facts, no hallucination. Abstractive: generate; can paraphrase, more concise, but may hallucinate. Hybrid approaches exist."

Q28: What is question answering?
> "Answer question given context. Extractive: span from context (SQuAD). Generative: generate answer (e.g. T5). Open-domain: retrieve + answer (RAG). Metrics: Exact Match, F1 for span."

Q29: What is text similarity?
> "Measure how similar two texts are. Methods: TF-IDF cosine, embedding cosine (Word2Vec, BERT), STS benchmarks. Use for deduplication, retrieval, clustering."

Q30: What is semantic similarity?
> "Meaning-based, not just lexical. 'car' and 'automobile' similar. Embeddings capture this. Sentence-BERT, InferSent for sentence similarity. Critical for semantic search."

Q31: What is transfer learning in NLP?
> "Pretrain on large corpus (MLM, etc.); fine-tune on downstream task. BERT, GPT, T5. Saves data and compute. Freeze early layers for small data; full fine-tune for large data."

Q32: What is fine-tuning?
> "Continue training pretrained model on your task. Update some or all weights. Learning rate usually lower. Requires task-specific labeled data. LoRA for parameter-efficient fine-tuning."

Q33: Freeze vs fine-tune layers?
> "Freeze: keep pretrained weights; train only head or last layers. Faster, less data needed. Fine-tune: update all layers. More adaptation, needs more data. Common: freeze early, fine-tune late."

Q34: What is MLM (Masked Language Modeling)?
> "Mask 15% of tokens; predict them from context. BERT's pretraining. Forces bidirectional understanding. Variants: whole-word masking, span masking."

Q35: What is next-sentence prediction (NSP)?
> "Binary task: do two sentences follow each other? BERT used it; often dropped (RoBERTa)—MLM sufficient. Replaced by harder tasks in some models."

Q36: What is span corruption (T5)?
> "Mask contiguous spans; predict them. More challenging than single-token MLM. T5 uses it for pretraining. Good for seq2seq pretraining."

Q37: What is data augmentation for NLP?
> "Back-translation: translate to another language and back. Synonym replacement, random swap/delete. EDA (Easy Data Augmentation). Improves robustness; use carefully to avoid artifacts."

Q38: What is the difference between NLU and NLG?
> "NLU: understanding—intent, entities, sentiment. NLG: generation—text from meaning or data. Chatbots need both: NLU to understand, NLG to respond."

Q39: What is intent classification?
> "Classify user intent from utterance: book_flight, cancel_order, etc. Used in chatbots, voice assistants. Supervised; needs labeled examples per intent."

Q40: What is slot filling?
> "Extract parameters for intent. E.g. book_flight needs origin, destination, date. Often joint with intent (BERT-based). Part of dialogue state tracking."

Q41: What is coreference resolution?
> "Link pronouns and references to entities. 'John said he would come'—he → John. Used in QA, summarization. Models: neural coref, SpanBERT."

Q42: What is dependency parsing?
> "Parse sentence into dependency tree—head-modifier relations. Useful for information extraction, grammar. Models: transition-based, graph-based. spaCy provides dependency parses."

Q43: What is constituency parsing?
> "Parse into phrase structure tree (NP, VP, etc.). Used in some MT, grammar applications. Less common than dependency in modern NLP."

Q44: What is POS tagging?
> "Part-of-speech: noun, verb, adjective, etc. Per-token classification. Used as feature or preprocessing. Standard in pipelines (spaCy, NLTK)."

Q45: What is stop word removal?
> "Remove common words (the, is, a). Reduces noise; can hurt (e.g. 'not' in sentiment). Less critical with modern embeddings. Use for BoW/TF-IDF; often skip for BERT."

Q46: What is stemming vs lemmatization?
> "Stemming: crude chop (running → run). Lemmatization: dictionary-based (better → good). Lemmatization more accurate; stemming faster. Use for classical NLP; less for neural."

Q47: What is a language model?
> "Models probability distribution over sequences. Predict next token given previous. Used for generation, scoring. N-gram (classic) vs neural (GPT, BERT MLM)."

Q48: What is beam search in NLG?
> "Keep top-k hypotheses at each step; expand; keep best k. Finds higher-probability sequences than greedy. Used in MT, summarization. Slower; tune beam size."

Q49: What is nucleus (top-p) sampling?
> "Sample from smallest set of tokens with cumulative probability ≥ p. Filters low-probability tail. More diverse than greedy; more focused than random. Common for open-ended generation."

Q50: What is knowledge distillation?
> "Train small model to mimic large model's outputs. Reduces size and latency. Student learns from teacher's soft labels. Used for model compression."

Q51: What is model compression for NLP?
> "Distillation, pruning, quantization. Goal: smaller, faster model with minimal quality loss. Critical for deployment (mobile, edge)."

Q52: What is zero-shot classification?
> "Classify into unseen categories—no training examples for those labels. Use NLI (e.g. 'premise: text, hypothesis: This is about X') or prompting. BERT NLI, GPT prompting."

Q53: What is few-shot learning in NLP?
> "Learn from few examples. In-context learning: provide examples in prompt (GPT). Or meta-learning. Reduces need for large labeled sets."

Q54: What is cross-lingual transfer?
> "Model trained on one language works on others. Multilingual BERT, XLM-R. Zero-shot or few-shot transfer. Challenges: low-resource languages, script differences."

Q55: How do you evaluate an NLP model?
> "Task-specific: F1 for NER/classification, BLEU for MT, ROUGE for summarization, Exact Match for QA. Intrinsic: perplexity for LMs. Human eval for quality. Consider bias, robustness, latency."

---

## Key Talking Points

- Tokenization: BPE/WordPiece for subword; handles OOV.
- Embeddings: Word2Vec static; BERT contextual.
- NER: BIO tagging; span vs token.
- Seq2seq + attention; BLEU, ROUGE, perplexity.
- Transfer learning: pretrain → fine-tune; freeze early layers.
- Evaluation: task-specific metrics; human eval when possible.
