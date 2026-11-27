
<div align="center">

# 🧠 AI Memory Reconstruction
### From Digital Footprint to Intelligent Memories

**Search Your Past • Reconstruct Your Memories • Understand Your Journey**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Artificial Intelligence](https://img.shields.io/badge/Artificial_Intelligence-8B5CF6?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq_AI-F55036?style=for-the-badge)
![RAG](https://img.shields.io/badge/RAG-2563EB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Working_Prototype-success?style=for-the-badge)

🎓 **B.Tech CSE Major Project | KIET | Batch 2027**

---

[Overview](#-project-overview) •
[Features](#-key-features) •
[Architecture](#-system-architecture) •
[Installation](#-installation--setup) •
[Team](#-project-team)

</div>

---

## 📌 Project Overview

**AI Memory Reconstruction from Digital Footprint** is an
AI-powered personal memory assistant that transforms
stored digital activities into meaningful, searchable,
and context-aware memories.

The system combines **Semantic Search**, **Natural Language
Processing (NLP)**, and **Retrieval-Augmented Generation (RAG)**
to help users retrieve and reconstruct their past activities.

> 💡 Instead of remembering exact keywords, simply ask
> a question in natural language and let AI retrieve
> relevant memories.

---

## 🎯 Problem Statement

In today's digital world, information is scattered across
multiple platforms, making it difficult to recall past
activities and learning experiences.

Traditional search systems have several limitations:

- Dependence on exact keyword matching.
- Difficulty understanding contextual relationships.
- Fragmented digital information.
- Lack of intelligent memory reconstruction.

Our project addresses these challenges through AI-powered
semantic retrieval and contextual answer generation.

---

## ✨ Key Features

| Feature | Description |
|:---|:---|
| 🧠 AI Memory Assistant | Ask questions about past activities |
| 🔍 Semantic Search | Retrieve information based on meaning |
| 🔑 Keyword Search | Traditional word-based retrieval |
| 📅 Memory Timeline | Organize activities chronologically |
| 🤖 Generative AI | Generate contextual responses using Groq |
| 🗄️ Memory Storage | Structured SQLite database |
| 📚 Topic Reconstruction | Group related memories using tags |
| ⚡ REST API | FastAPI-powered backend |
| 🛡️ Fallback Mechanism | Return retrieved memories if AI generation fails |
| 📊 Evaluation | Precision, Recall and F1 Score |

---

## 🏗 System Architecture

```mermaid
flowchart TD
    A[Digital Footprint / JSON Data] --> B[(SQLite Database)]
    C[User Question] --> D[FastAPI Backend]
    B --> E[Sentence Transformer]
    D --> E
    E --> F[Text Embeddings]
    F --> G[Cosine Similarity]
    G --> H[Top 3 Relevant Memories]
    H --> I[RAG Context Generation]
    I --> J[Groq - GPT OSS 120B]
    J --> K[AI Generated Response]
    H --> L[Fallback Response]

    style A fill:#2563eb,color:#fff
    style B fill:#0f766e,color:#fff
    style C fill:#2563eb,color:#fff
    style E fill:#7c3aed,color:#fff
    style G fill:#7c3aed,color:#fff
    style H fill:#0891b2,color:#fff
    style J fill:#ea580c,color:#fff
    style K fill:#16a34a,color:#fff
```

---

## ⚙️ How It Works

| Step | Process |
|:---:|:---|
| 01 | Import digital activities from structured JSON data |
| 02 | Store memory records inside SQLite |
| 03 | Receive a natural language question |
| 04 | Convert text into numerical embeddings |
| 05 | Calculate cosine similarity |
| 06 | Retrieve the top three ranked memories |
| 07 | Provide retrieved context to the LLM |
| 08 | Generate a human-readable response |

---

## 💻 Technology Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square)
![JSON](https://img.shields.io/badge/JSON-000000?style=flat-square&logo=json&logoColor=white)

</div>

| Component | Technology |
|:---|:---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | SQLite |
| Embedding Model | all-MiniLM-L6-v2 |
| Similarity Algorithm | Cosine Similarity |
| AI Model | GPT-OSS-120B |
| AI Inference Platform | Groq API |
| Application Server | Uvicorn |
| Data Format | JSON |
| AI Architecture | Retrieval-Augmented Generation |

---

## 📂 Project Structure

```text
Source_Code/
│
├── main.py
├── ai_generate.py
├── ai_memory.py
├── memory.py
├── memory_search.py
├── memory_summary.py
├── semantic_search.py
├── reconstruct.py
├── evaluate_retrieval.py
│
├── sample_memory_data.json
├── mydatabase.db
├── retrieval_results.csv
├── requirements.txt
├── .gitignore
└── README.md
```

### 📄 Module Description

| File | Responsibility |
|:---|:---|
| main.py | FastAPI application and API endpoints |
| ai_generate.py | AI response generation using Groq |
| ai_memory.py | Database memory retrieval |
| memory.py | JSON data ingestion |
| memory_search.py | Keyword-based search |
| semantic_search.py | Embedding-based semantic retrieval |
| memory_summary.py | Topic-wise memory organization |
| reconstruct.py | Memory reconstruction using tags |
| evaluate_retrieval.py | Retrieval performance evaluation |
| mydatabase.db | SQLite memory storage |

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/cse-kiet/PCSE27-64.git
cd PCSE27-64/Source_Code
```

### 2️⃣ Install Dependencies

```bash
pip install fastapi uvicorn groq sentence-transformers scikit-learn python-dotenv
```

### 3️⃣ Configure Groq API Key

Generate your API key from:

https://console.groq.com/keys

For Windows PowerShell:

```powershell
$env:GROQ_API_KEY="YOUR_API_KEY"
```

For Linux or macOS:

```bash
export GROQ_API_KEY="YOUR_API_KEY"
```

> ⚠️ Never expose your actual API key or upload
> your private `.env` file to GitHub.

### 4️⃣ Initialize the Database

Run this only if the database has not already
been populated.

```bash
python memory.py
```

### 5️⃣ Start the Application

```bash
python -m uvicorn main:app
```

### 6️⃣ Open in Browser

| Service | URL |
|:---|:---|
| Backend Server | http://127.0.0.1:8000 |
| Swagger API Interface | http://127.0.0.1:8000/docs |

---

## 🔗 API Endpoints

| Method | Endpoint | Function |
|:---:|:---|:---|
| GET | `/` | Server status |
| GET | `/memory/ask` | Ask questions about memories |
| GET | `/memory/reconstruct` | Reconstruct stored activities |

---

## 💬 Example Demonstration

### User Question

> How many binary search questions did I solve?

### AI Response

```json
{
  "question": "How many binary search questions did I solve?",
  "answer": "You solved 3 binary search questions on September 2, 2026.",
  "source": "Groq",
  "retrieved_memories": 3
}
```

### Try More Questions

- What did I learn about binary search?
- Which college assignment did I submit?
- What progress did I make on my AI project?
- What did I learn about Python?

---

## 📊 Performance Evaluation

The retrieval evaluation module is designed to measure
system performance using the following metrics:

| Metric | Purpose |
|:---|:---|
| Precision | Relevance of retrieved records |
| Recall | Coverage of expected relevant records |
| F1 Score | Balance between precision and recall |
| Cosine Similarity | Semantic relationship between text vectors |

The research framework also explores factual alignment,
event clustering, retrieval latency, and narrative coherence.

---

## 🔐 Privacy & Security

- API keys are managed through environment variables.
- Memory records are stored in a local SQLite database.
- AI generation uses retrieved memory context.
- Prompt restrictions help reduce unsupported responses.
- Only authorized data should be processed.
- Selected memory context is sent to Groq for AI generation.

---

## 🌍 Applications

- 🎓 Student learning history
- 📚 Personal knowledge management
- 💼 Professional activity tracking
- 📝 Academic project management
- 🔍 Intelligent information retrieval
- 🧠 Personal digital memory assistance

---

## 🔮 Future Scope

- [ ] Multimodal memory reconstruction
- [ ] Browser history integration
- [ ] Calendar and email integration
- [ ] Interactive memory timeline
- [ ] FAISS / ChromaDB vector indexing
- [ ] Temporal event clustering
- [ ] Confidence scoring and uncertainty detection
- [ ] Offline AI processing
- [ ] Wearable device integration
- [ ] Knowledge graph representation

---

## 📑 Research Paper

### AI Memory Reconstruction from Digital Footprint

Our research explores the integration of semantic
retrieval, digital footprint analysis, temporal clustering,
and evidence-based Retrieval-Augmented Generation for
personal memory reconstruction.

The following academic documents are available in
the main repository:

- 📕 Research Paper
- 📊 Major Project Presentation
- 📋 Project Synopsis
- 💻 Complete Source Code

[View Main Repository](https://github.com/cse-kiet/PCSE27-64)

---

## 👥 Project Team

<div align="center">

| Research Team Members |
|:---:|
| Sameer Singh Modanwal |
| Mansi |
| Anshika |
| Mukul Sharma |
| Ankur Bhardwaj |

### 🏫 Department of Computer Science & Engineering

**Krishna Institute of Engineering & Technology (KIET)**

Ghaziabad, Uttar Pradesh, India

**Academic Batch: 2027**

</div>

---

## 📌 Conclusion

AI Memory Reconstruction demonstrates how artificial
intelligence can transform fragmented digital information
into meaningful and accessible personal memories.

By integrating structured storage, semantic search, and
Retrieval-Augmented Generation, the system provides an
intelligent approach to digital memory retrieval.

---

<div align="center">

### 🧠 Your Digital Past. Intelligently Reconstructed.

**Developed with Python, Artificial Intelligence & Innovation**

⭐ Star this repository if you find the project useful!

![Made with Python](https://img.shields.io/badge/Made_with-Python-blue?style=for-the-badge&logo=python)
![Academic Project](https://img.shields.io/badge/Academic-Major_Project-purple?style=for-the-badge)

**KIET | Computer Science & Engineering | 2027**

</div>
