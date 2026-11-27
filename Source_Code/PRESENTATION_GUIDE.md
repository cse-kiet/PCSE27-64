# AI Memory Reconstruction — Presentation & Demo Guide

## 1. Project title
**AI Memory Reconstruction: Semantic Retrieval and AI-Based Memory Reconstruction**

## 2. One-minute explanation
"AI Memory Reconstruction is a system that stores structured activity memories in SQLite, converts memories and user questions into semantic embeddings, retrieves the most relevant memories using cosine similarity, and uses a large language model to reconstruct a natural-language answer. FastAPI exposes the system through an API and Swagger UI."

## 3. Architecture
User Question
→ FastAPI
→ Semantic Search
→ Sentence Transformer (`all-MiniLM-L6-v2`)
→ Cosine Similarity
→ Top-K Memories
→ Groq LLM
→ Reconstructed Answer

The database stores:
- date
- time
- source
- activity
- category
- content
- tags

## 4. Files to explain
- `sample_memory_data.json`: sample structured memories.
- `mydatabase.db`: SQLite database.
- `ai_memory.py`: reads memory records from SQLite.
- `semantic_search.py`: creates embeddings and ranks memories with cosine similarity.
- `memory_search.py`: keyword-based baseline.
- `ai_generate.py`: sends retrieved memories to Groq and reconstructs an answer.
- `main.py`: FastAPI endpoints.
- `evaluate_retrieval.py`: retrieval evaluation code supplied in the project.
- `evaluate_semantic.py`: semantic-search evaluation script for the same 20 test queries.
- `showcase_demo.py`: presentation-friendly end-to-end demonstration.

## 5. Run steps on Windows

### Install packages
```powershell
pip install -r requirements.txt
```

### Set the Groq key
```powershell
$env:GROQ_API_KEY="YOUR_NEW_GROQ_KEY"
```

Check:
```powershell
python -c "import os; print('Groq key loaded:', bool(os.getenv('GROQ_API_KEY')))"
```

It should print:
`Groq key loaded: True`

### Start API
```powershell
uvicorn main:app --reload
```

Open:
`http://127.0.0.1:8000/docs`

### Or run the presentation demo
```powershell
python showcase_demo.py
```

### Or run terminal chat
```powershell
python ai_generate.py
```

## 6. Best live demo sequence

### Demo 1 — Semantic meaning
Ask:
> What did I learn about searching algorithms?

Expected memory theme:
- binary search and time complexity
- binary search practice
- binary search interview questions

### Demo 2 — Python
Ask:
> What Python-related learning did I do?

Expected memory:
- Python API tutorial
- FastAPI repository

### Demo 3 — Project
Ask:
> What work did I do on my AI Memory Reconstruction project?

Expected memory:
- first version of the pipeline
- timeline and AI search features
- weekly reflection

### Demo 4 — DBMS
Ask:
> What DBMS-related activities did I complete?

Expected memory:
- DBMS lecture
- DBMS assignment

## 7. Important limitation to state honestly
Pure semantic similarity is not a full temporal reasoning engine. A query such as "What did I do last Sunday?" can retrieve semantically similar records from other dates. This is a useful limitation to mention.

## 8. Research result already available
The supplied retrieval-results CSV contains the earlier keyword-baseline evaluation:
- Average Precision: 87.75%
- Average Recall: 100.00%
- Average F1: 92.02%

Do **not** claim semantic-search metrics until `evaluate_semantic.py` has been run on the presentation machine.

## 9. Viva questions and short answers

### Q1. Why SQLite?
"SQLite is lightweight, local, serverless, and suitable for structured personal-memory records."

### Q2. Why semantic search?
"Keyword search depends on exact words. Semantic search represents text as embeddings, so conceptually related questions and memories can match even when the wording differs."

### Q3. What model is used for embeddings?
"`all-MiniLM-L6-v2` from Sentence Transformers."

### Q4. How is similarity calculated?
"Cosine similarity is calculated between the question embedding and stored-memory embeddings."

### Q5. Why Groq?
"It provides an external LLM inference layer for natural-language reconstruction while the core memory database and retrieval pipeline remain under the application's control."

### Q6. What does the LLM receive?
"Only the top retrieved memories plus the user's question. The prompt explicitly tells the model not to invent information."

### Q7. What is the role of FastAPI?
"FastAPI exposes the memory retrieval and reconstruction functions as HTTP endpoints and provides Swagger UI for testing."

### Q8. What is the main limitation?
"Temporal questions need explicit date/time filtering. Pure semantic similarity can return relevant-looking memories from the wrong date."

### Q9. What is future work?
"Hybrid retrieval combining semantic similarity with temporal and metadata filters, larger real-world datasets, better evaluation, and privacy-preserving authorized data ingestion."

## 10. Presentation order
1. Problem
2. Existing limitation
3. Proposed solution
4. Architecture
5. Database structure
6. Semantic retrieval
7. AI reconstruction
8. FastAPI integration
9. Live demo
10. Evaluation
11. Limitations
12. Future work


## 11. Browser Frontend Demo

The project now includes a complete frontend in the `frontend/` folder.

Start FastAPI:

```powershell
uvicorn main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/
```

The frontend demonstrates:
- API status
- number of stored memories
- source/category statistics
- natural-language memory search
- AI answer and retrieval source
- memory timeline
- system architecture

For the live presentation, use the browser frontend first because it gives a visual demonstration. Keep Swagger open in another tab to show the API implementation.

## 12. Recommended presentation flow

1. Open the frontend dashboard.
2. Explain the architecture shown on the page.
3. Show the Memory Timeline.
4. Click: "What did I learn about searching algorithms?"
5. Explain semantic retrieval and the AI answer.
6. Click the Python question.
7. Click the AI Memory Reconstruction project question.
8. Open `/docs` in another tab and show the FastAPI endpoints.
9. If asked about implementation, open `semantic_search.py` and `ai_generate.py`.
10. If asked about evaluation, run `evaluate_semantic.py`.

## 13. Important demo fallback

If Groq is temporarily unavailable:
- the frontend will show the semantic-search fallback;
- explain that the retrieval layer is local and still works;
- say the external LLM is an optional generation layer with provider rate limits.

Do not claim an LLM response was generated if the source badge says `semantic_search`.
