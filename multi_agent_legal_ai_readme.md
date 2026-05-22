# Multi-Agent Legal Strategy System

## Overview

The Multi-Agent Legal Strategy System is an AI-powered legal consultation and legal reasoning platform built using FastAPI, LangGraph, LangChain, Retrieval-Augmented Generation (RAG), and Google Gemini models.

The system uses multiple specialized AI agents that collaboratively analyze legal queries, retrieve relevant legal case documents, generate legal strategies, and review outputs for hallucinations and inconsistencies.

The project is designed for Indian legal query assistance using Supreme Court judgment datasets and semantic retrieval.

---

# Features

- Multi-agent legal reasoning pipeline
- Retrieval-Augmented Generation (RAG)
- Semantic legal document search using FAISS
- Supreme Court judgment PDF ingestion
- Legal strategy generation
- Hallucination and consistency review agent
- FastAPI backend API
- LangGraph workflow orchestration
- HuggingFace embeddings
- Modular and scalable architecture
- Metadata-aware legal retrieval

---

# Architecture

```text
User Query
    ↓
Planner Agent
    ↓
Retrieval Agent (RAG)
    ↓
Analysis Agent
    ↓
Strategy Agent
    ↓
Reviewer Agent
    ↓
Final Legal Response
```

---

# Tech Stack

## Backend

- Python
- FastAPI
- LangGraph
- LangChain
- Pydantic

## LLM

- Google Gemini API
- Gemini 2.5 Flash / Gemini 1.5 Pro

## RAG & Vector Search

- FAISS Vector Database
- HuggingFace Embeddings
- Sentence Transformers

## Dataset Processing

- PyPDFLoader
- RecursiveCharacterTextSplitter

---

# Project Structure

```text
Multi-Agent_Legal_Strategy_System/
│
├── app/
│   ├── agents/
│   │   ├── planner_agent.py
│   │   ├── retrieval_agent.py
│   │   ├── analysis_agent.py
│   │   ├── strategy_agent.py
│   │   └── reviewer_agent.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── graph/
│   │   ├── state.py
│   │   └── workflow.py
│   │
│   ├── rag/
│   │   └── vector_store.py
│   │
│   └── main.py
│
├── data/
│   └── supreme_court_judgments/
│
├── faiss_index/
│
├── create_vector_db.py
├── test_planner.py
├── requirements.txt
└── README.md
```

---

# Agent Responsibilities

## 1. Planner Agent

Breaks user legal queries into structured legal research and reasoning tasks.

### Responsibilities

- Understand legal query
- Generate task breakdown
- Prepare workflow reasoning structure

---

## 2. Retrieval Agent

Retrieves semantically relevant legal documents from the FAISS vector database.

### Responsibilities

- Perform similarity search
- Retrieve top-k legal chunks
- Provide legal context for reasoning

---

## 3. Analysis Agent

Analyzes retrieved legal documents and performs legal reasoning.

### Responsibilities

- Analyze legal issues
- Interpret retrieved case law
- Generate legal understanding

---

## 4. Strategy Agent

Generates legal strategy recommendations.

### Responsibilities

- Suggest legal actions
- Identify risks
- Recommend precautions
- Provide next steps

---

## 5. Reviewer Agent

Reviews generated legal responses for quality and hallucinations.

### Responsibilities

- Detect hallucinations
- Check unsupported claims
- Validate legal relevance
- Detect inconsistencies
- Provide confidence score

---

# RAG Pipeline

## Dataset

The system uses Supreme Court judgment PDFs as the legal knowledge base.

## Processing Steps

1. Load PDF files recursively
2. Extract text from pages
3. Add metadata:
   - case name
   - year
   - source file
4. Chunk documents
5. Generate embeddings
6. Store vectors in FAISS
7. Perform semantic retrieval during queries

---

# Embedding Model

```python
sentence-transformers/all-MiniLM-L6-v2
```

---

# Vector Database

```python
FAISS
```

---

# API Endpoints

## Home Route

```http
GET /
```

### Response

```json
{
  "message": "Legal AI System Running"
}
```

---

## Legal Query Route

```http
POST /legal-query
```

### Request Body

```json
{
  "query": "Can police arrest someone without a warrant in India?"
}
```

### Response

```json
{
  "response": "Generated legal response"
}
```

---

# Installation

## Requirements

Install all dependencies:

```txt
fastapi
uvicorn
langchain
langgraph
llama-index
faiss-cpu
sentence-transformers
python-dotenv
pydantic
google-generativeai
langchain-google-genai
pypdf
```

Or install via requirements file:

```bash
pip install -r requirements.txt
```

# Installation

## 1. Clone Repository

```bash
git clone <repository-url>
cd Multi-Agent_Legal_Strategy_System
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Linux / Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
```

---

# Creating the FAISS Vector Database

Run:

```bash
python create_vector_db.py
```

This will:

- Load Supreme Court PDFs
- Generate embeddings
- Create FAISS index
- Save vector database locally

---

# Running the Application

## Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

Server will run at:

```text
http://127.0.0.1:8000
```

---

# Testing the Planner Agent

Run:

```bash
python test_planner.py
```

Example query:

```text
My bank account was emptied after an online fraud transaction.
```

---

# Example Legal Queries

- Can police arrest someone without a warrant in India?
- My landlord is not returning my security deposit.
- My bank account was emptied after an online fraud transaction.
- My employer terminated me without notice.
- A seller accepted payment but never delivered the product.

---

# Future Improvements

- Add memory-enabled agents
- Add conversational chat interface
- Integrate Indian legal statutes database
- Add citation-aware legal reasoning
- Add multilingual support
- Add authentication system
- Add frontend dashboard
- Add streaming responses
- Add judge prediction and case outcome analysis
- Deploy on cloud infrastructure

---

# Challenges Solved

- Multi-agent orchestration using LangGraph
- RAG-based legal retrieval
- PDF ingestion pipeline
- Semantic legal search
- Hallucination reduction
- Legal response validation
- Batch FAISS indexing for large datasets
- CPU-friendly embedding pipeline

---

# Disclaimer

This project is for educational and research purposes only.

The generated responses are AI-generated legal assistance outputs and should not be considered professional legal advice.

Always consult a licensed legal professional for real legal matters.

---

# Author

Amisha



