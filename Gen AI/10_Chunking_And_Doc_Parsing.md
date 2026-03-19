# Chunking & Document Parsing – Interview Guide

---

## Chunking

### Q: What is chunking?
**A:** Splitting documents into smaller segments before embedding. Ensures each vector fits context and retrieval returns relevant pieces.

### Q: Typical chunk size?
**A:** 256–512 tokens. Overlap 10–20% for continuity across boundaries.

### Q: How is chunk ID generated?
**A:** Common approaches:
1. **UUID**: `uuid.uuid4().hex` – unique, no semantics
2. **Content hash**: `hashlib.sha256(chunk_text.encode()).hexdigest()` – same content = same ID (dedup)
3. **Composite**: `f"{doc_id}_{chunk_index}"` – traceable to source
4. **LangChain**: `Document` has `id` or `metadata["id"]`; Chroma auto-generates if missing

### Q: Chunking strategies?
**A:**
- **RecursiveCharacterTextSplitter**: Split by separators (\\n\\n, \\n, space), keep chunk size.
- **Semantic**: Split at sentence boundaries; merge until semantic unit (e.g. paragraph).
- **Section-based**: By headers (Markdown), sections (PDF); preserve structure.
- **Fixed**: Character/token count; simple but can cut mid-sentence.

### Q: Overlap – why?
**A:** Prevents losing context at boundaries; adjacent chunks share some text so retrieval can include both.

---

## Document Parsing

### Q: Parsers for PDF, DOCX, HTML?
**A:**
- **PDF**: PyPDF2, pypdf, pdfplumber, PyMuPDF (layout + tables)
- **DOCX**: python-docx
- **HTML**: BeautifulSoup, lxml

### Q: What is Docling?
**A:** IBM’s document parsing library. Converts PDFs, images, DOCX to structured format (markdown, JSON). Uses ML for layout detection (tables, figures, headers). Better for complex layouts than simple PyPDF.

### Q: Models/libraries for parsing?
**A:**
- **Docling**: Layout detection, table extraction
- **Unstructured.io**: Multi-format, chunking, table extraction
- **LayoutLM, Donut**: Vision+text models for document understanding
- **Tesseract**: OCR for images

---

## Interview One-Liners

| Topic | Answer |
|-------|--------|
| Chunk size | 256–512 tokens, 10–20% overlap |
| Chunk ID | UUID, content hash, or doc_id + index |
| Recursive splitter | Split by \\n\\n, \\n, space; respect chunk_size |
| Docling | IBM parser for layout-aware extraction from PDF/DOCX |
