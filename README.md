 ## RAG Pipeline Optimizer

 A full-stack system to evaluate and optimize Retrieval-Augmented Generation (RAG) pipelines using multiple configurations and performance metrics.


 ## Project Overview

This project allows users to:
- Upload documents (PDFs)
- Run multiple RAG pipelines
- Compare pipeline performance
- Automatically select the best pipeline based on metrics


---

##  Tech Stack

### Backend (RAG Engine)
- Python (FastAPI)
- Sentence Transformers
- Vector Search

### Backend (Storage)
- Java Spring Boot
- MySQL
- JPA/Hibernate

### Frontend
- React (Vite)
- Recharts (Visualization)

---

## 🔬 Features

-  Multiple RAG pipelines
-  Vector, Hybrid, Multi-query retrieval
-  Pipeline comparison dashboard
-  Leaderboard ranking
-  Metrics:
  - Answer Relevance
  - Faithfulness
  - Ground Truth Matching
  - Latency
-  Best pipeline selection with explanation

---

##  Example Output

- Best Pipeline: `hybrid-search`
- Reason: High faithfulness + good relevance
- Metrics:
  - Relevance: 0.46
  - Faithfulness: 0.59

---

##  How to Run

 ### 1. Python Backend
```bash
cd rag-python-backend
pip install -r requirements.txt
uvicorn main:app --reload

2. Spring Boot Backend
    Run using IntelliJ:
        Run RagBackendApplication.java
3. React Frontend
cd rag-dashboard
npm install
npm run dev


Future Improvements

 Top-K tuning (retrieval depth)

 Cost-aware optimization

 Intelligent pipeline selection

Real hybrid search (BM25 + vector)

 Benchmark dataset evaluation



 Author
VishnuGogineni  
Maintained By
VishnuGogineni