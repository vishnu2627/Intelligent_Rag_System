import time

from backend.pdf_reader import extract_text
from backend.chunker import chunk_text
from backend.vector_store import store_embeddings, search
from backend.hybrid_search import keyword_search
from backend.multi_query import generate_queries
from backend.llm import generate_answer
from backend.reranker import rerank_documents

#pipeline_runner.py
def run_pipeline(question, config):

    start = time.time()

    # -----------------------------
    # 1 Load document
    # -----------------------------
    #text = extract_text("data/rag_definition.pdf")

    # -----------------------------
    # 2 Chunking
    # -----------------------------
   # chunks = chunk_text(text, chunk_size=config["chunk_size"])
   
   #  USE EXISTING VECTOR DB (from uploaded docs)
    chunks = []   # only needed for hybrid keyword search fallback

    # -----------------------------
    # 3 Embedding + Indexing
    # -----------------------------
    if config.get("index", False):
        store_embeddings(chunks, model_name=config["embedding_model"])

    retrieved_docs = []

    # =============================
    # VECTOR RETRIEVAL
    # =============================
    if config["retrieval"] == "vector":

        results = search(question, model_name=config["embedding_model"])

        if results["documents"] and len(results["documents"][0]) > 0:
            retrieved_docs = results["documents"][0]

    # =============================
    # MULTI QUERY RETRIEVAL
    # =============================
    elif config["retrieval"] == "multi_query":

        queries = generate_queries(question)

        all_docs = []

        for q in queries:

            results = search(q, model_name=config["embedding_model"])

            if results["documents"] and len(results["documents"][0]) > 0:
                all_docs.extend(results["documents"][0])

        retrieved_docs = list(set(all_docs))

    # =============================
    # HYBRID RETRIEVAL
    # =============================
    elif config["retrieval"] == "hybrid":

        vector_results = search(question, model_name=config["embedding_model"])

        vector_docs = []

        if vector_results["documents"] and len(vector_results["documents"][0]) > 0:
            vector_docs = vector_results["documents"][0]

        # ✅ FIX: avoid BM25 crash
        if chunks:
            keyword_docs = keyword_search(chunks, question)
        else:
            keyword_docs = []

        retrieved_docs = list(set(vector_docs + keyword_docs))
    # =============================
    # RERANKING (OPTIONAL)
    # =============================
    if config.get("rerank", False) and retrieved_docs:

        retrieved_docs = rerank_documents(question, retrieved_docs)

    # -----------------------------
    # Build context
    # -----------------------------
    context = " ".join(retrieved_docs)

    # -----------------------------
    # Generate answer
    # -----------------------------
    answer = generate_answer(context, question)

    latency = time.time() - start

    return {
        "pipeline": config["name"],
        "chunk_size": config["chunk_size"],
        "embedding_model": config["embedding_model"],
        "search_type": config["retrieval"],
        "latency_seconds": latency,
        "context_length": len(context),
        "answer": answer,
        "context": context
    }