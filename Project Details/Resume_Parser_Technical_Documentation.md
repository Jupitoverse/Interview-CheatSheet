# Resume Parser - Technical Documentation

> Complete project and implementation details for interview preparation.

---

## 1. Project Overview

**Resume Parser** extracts structured information from resumes (PDF/DOCX) using an LLM. It exposes a REST API and provides a Streamlit UI for upload and visualization.

### Key Capabilities
- Extract contact, summary, work experience, education, skills, certifications, awards, personal projects
- Parse table data (e.g., educational details in tabular format)
- LLM-based extraction (Ollama/llama2) with rule-based fallback
- REST API with Swagger docs
- Conditional UI display (only show sections with data)

---

## 2. Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Streamlit  │────▶│   FastAPI   │────▶│   Parser    │
│     UI      │     │   Backend   │     │  + LLM      │
└─────────────┘     └─────────────┘     └─────────────┘
       │                    │                    │
       │                    │                    ▼
       │                    │             ┌─────────────┐
       │                    └────────────▶│   Storage   │
       │                                  │  (JSON)    │
       └─────────────────────────────────┴─────────────┘
```

### Flow
1. User uploads PDF/DOCX via UI or API
2. Backend extracts text (PyMuPDF, pdfplumber for tables, python-docx)
3. Rule-based parser extracts contact (reliable for name/email/phone)
4. LLM (Ollama) extracts structured data for all sections
5. Contact data merged from rule-based (overrides LLM for accuracy)
6. Data stored in `data/resumes.json` and returned
7. UI displays only sections with data

---

## 3. Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | FastAPI, Uvicorn |
| Frontend | Streamlit |
| LLM | Ollama (llama2) |
| PDF/DOCX | PyMuPDF, pdfplumber, python-docx |
| Validation | Pydantic |
| Logging | Loguru |
| Storage | JSON file |

---

## 4. Project Structure

```
resume-parser/
├── README.md
├── requirements.txt
├── .env.example
├── FirstTimeSetup.bat      # One-time setup
├── RunProject.bat          # Run backend + frontend + open browser
├── run_servers.py          # Python launcher
├── app/
│   ├── main.py             # FastAPI app, routes
│   ├── models.py           # Pydantic models
│   ├── storage.py          # JSON storage
│   ├── services/
│   │   ├── parser.py       # Text & table extraction, rule-based parsing
│   │   └── llm_service.py  # Ollama LLM integration
│   └── utils/
│       └── logger.py       # Structured logging
├── ui/
│   └── streamlit_app.py    # Streamlit UI
├── data/
│   └── uploads/
└── Abhi/                   # Optional scripts
```

---

## 5. API Design

### Endpoints

| Method | Endpoint | Description | Status Codes |
|--------|----------|-------------|--------------|
| POST | `/api/upload` | Upload PDF/DOCX, extract, return `{document_id, data}` | 200, 400, 422, 500 |
| GET | `/api/resume/{document_id}` | Retrieve extracted resume | 200, 404 |
| GET | `/health` | Health check | 200 |

### Swagger
- URL: `http://localhost:8000/docs`
- Auto-generated from FastAPI docstrings

### Error Handling
- **400**: Invalid file type, missing filename, file too large
- **404**: Resume not found (GET)
- **422**: Could not extract text
- **500**: Internal server error

---

## 6. Data Models (Pydantic)

### ContactInfo
- name, email, phone, location, current_profile

### WorkExperience
- company, role, duration, years_at_company
- responsibilities, project, client, technologies

### Education
- degree, institution, year, grade

### Certification
- name, issuer, year

### PersonalProject
- name, description, technologies, url

### ResumeData
- contact, professional_summary, total_years_experience
- work_experience, education, skills, technical_skills, soft_skills
- certifications, awards, personal_projects

---

## 7. Extraction Pipeline

### Text Extraction
- **PDF**: PyMuPDF (`get_text`) + pdfplumber (`extract_tables`)
- **DOCX**: python-docx paragraphs + tables
- Table data appended as `[TABLE DATA]` for LLM parsing

### Rule-Based Parser (Fallback)
- Email: regex `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`
- Phone: regex `\+?[\d\s\-().]{10,25}`
- Name: lines before email, Title Case/ALL CAPS, exclude NOT_NAME_WORDS
- Location: lines with city/country keywords
- Sections: regex + header detection

### PDF Spacing Normalization
- Handles `"A b h i s h e k"` → `"Abhishek"` (PDF artifact)

### LLM Prompt
- JSON schema with all fields
- Temperature 0, num_predict 2048
- Fallback to rule-based on connection/timeout/parse error

---

## 8. Key Implementation Details

### Hybrid Extraction
- **Contact**: Always use rule-based (more reliable for name/email/phone)
- **Other sections**: Use LLM when available

### Table Parsing
- pdfplumber: `page.extract_tables()` for PDF
- python-docx: `doc.tables` for DOCX
- Rows joined with `|`, header rows skipped

### Storage
- `data/resumes.json`: keyed by document_id
- `{document_id: {document_id, filename, data, created_at}}`

---

## 9. Python Best Practices Used

- **PEP 8**: Naming, formatting
- **Type hints**: All functions
- **Docstrings**: Modules, classes, functions
- **Separation of concerns**: routes, services, models, utils
- **Logging**: Loguru with structured format
- **Environment variables**: `.env` for API keys (no hardcode)
- **Exception handling**: Try/except with meaningful messages

---

## 10. Run Instructions

```bash
# One-time setup
FirstTimeSetup.bat

# Run (backend, frontend, ollama pull, browser)
RunProject.bat
```

- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Frontend: http://localhost:8501

---

## 11. Interview Talking Points

1. **Architecture**: FastAPI + Streamlit, REST API, LLM integration
2. **Extraction**: Hybrid rule-based + LLM, table parsing for education
3. **Error handling**: HTTP status codes, validation, Pydantic
4. **Scalability**: JSON storage (can swap to DB), stateless API
5. **LLM**: Prompt engineering, JSON schema, fallback strategy
6. **Code quality**: Type hints, docstrings, separation of concerns
