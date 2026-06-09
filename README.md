# GenAI Code Assistant

An AI-powered repository analysis platform that enables developers to upload source code repositories, generate project summaries, perform intelligent code reviews, analyze dependencies using GraphRAG, and automatically generate professional README documentation.

---

## Features

### Repository Ingestion

* Upload source code repositories as ZIP files.
* Automatic extraction and processing of project files.
* Supports large multi-file codebases.

### Code Chunking & Embeddings

* Language-aware code chunking using LangChain.
* Semantic embeddings generated using Hugging Face Inference API.
* Vector storage using ChromaDB.

### Parsing & Graph Generation
* Abstract Syntax Tree (AST) parsing for code structure analysis.
* Neo4j graph database for storing code relationships.
* Tracks function calls, class dependencies, and module interactions.

### Repository Summarization

* AI-generated repository summaries.
* Detects:

  * Project purpose
  * Main modules
  * Core responsibilities
  * Technology stack
  * Architecture overview

### GraphRAG Integration

* AST-based code analysis.
* Dependency graph generation using Neo4j.
* Function call relationships.
* Class and module dependency tracking.

### Intelligent Code Review

* Bug detection.
* Code smell identification.
* Security issue analysis.
* Performance optimization suggestions.
* Refactoring recommendations.

### README Generation

* Automatically generates professional README.md files.
* Architecture-aware documentation.
* Installation instructions.
* API documentation.
* Project structure explanation.

### REST APIs

* Repository Upload API
* Summary API
* Code Review API
* README Generation API

### Streamlit Frontend

* Repository upload interface.
* Summary viewer.
* Code review dashboard.
* README preview and download.

---

## System Architecture
![alt text](image.png)

---

## Tech Stack

### Backend

* FastAPI
* Python 3.11+

### AI & LLM

* Groq
* Llama 3
* Hugging Face Inference API

### Retrieval

* LangChain
* ChromaDB

### GraphRAG

* Neo4j
* Python AST

### Database

* SQLite
* SQLAlchemy

### Frontend

* Streamlit

---

## Project Structure

```text
GenAI_Code_Assistant/
│
├── api/
│   └── rag_api.py
│
├── services/
│   ├── rag_api_services.py
│   ├── summary_service.py
│   ├── code_review_service.py
│   └── readme_service.py
│
├── repository/
│   ├── summary_repo.py
│   └── readme_repo.py
│
├── vectore_store/
│   └── vector_store.py
│
├── utils/
│   ├── llm.py
│   ├── ast_parser.py
│   ├── neo4j_manager.py
│   └── readme_prompt.py
│
├── database/
│   └── db_connection.py
│
├── pydantic_schemas/
│
├── frontend/
│   └── streamlit_app.py
│
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>

cd GenAI_Code_Assistant
```

### Create Virtual Environment

```bash
uv init
```

### Activate Environment

Linux / macOS:

```bash
source venv/bin/activate
```

```bash
uv sync
```

---

## Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_key

HF_TOKEN=your_huggingface_token

```

---

## Running Neo4j

Using Docker:

```bash
docker run \
    --name neo4j \
    -p 7474:7474 \
    -p 7687:7687 \
    -e NEO4J_AUTH=neo4j/password \
    neo4j
```

---

## Running FastAPI

```bash
uvicorn main:app --reload
```

Access Swagger UI:

```text
http://localhost:8000/docs
```

---

## Running Streamlit

```bash
streamlit run app.py
```

---

## API Endpoints

### Upload Repository

```http
POST /rag/upload
```

Uploads and processes a repository ZIP file.

---

## EndPoints 

### Repository Summary

```http
GET /rag/summary
```

Returns an AI-generated repository summary.

---

### Code Review

```http
POST /rag/review
```

Analyzes repository code and returns improvement suggestions.

---

### Generate README

```http
POST /rag/generate
```

Generates a professional README document.

---


