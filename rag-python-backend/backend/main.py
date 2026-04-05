from fastapi import FastAPI, UploadFile, File
from backend.chunker import chunk_text
from backend.embeddings import create_embeddings
from backend.vector_store import store_embeddings, search
from backend.llm import generate_answer
from backend.pipelines.pipeline_configs import pipelines
from backend.pipelines.pipeline_runner import run_pipeline
from backend.evaluator import evaluate_answers
from backend.pdf_reader import extract_text
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:5173"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins= origins,
    allow_credentials= True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)


# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
def home():
    return {"message": "RAG backend is running"}


# -----------------------------
# Chunking test
# -----------------------------
@app.get("/chunks")
def get_chunks():

    text = extract_text("data/rag_definition.pdf")
    chunks = chunk_text(text)

    return {
        "total_chunks": len(chunks),
        "first_chunk": chunks[0]
    }


# -----------------------------
# Embedding test
# -----------------------------
@app.get("/embeddings")
def generate_embeddings():

    text = extract_text("data/rag_definition.pdf")
    chunks = chunk_text(text)

    vectors = create_embeddings(chunks)

    return {
        "chunks": len(chunks),
        "embedding_dimension": len(vectors[0])
    }


# -----------------------------
# Store vectors
# -----------------------------
@app.get("/store")
def store_vectors():

    text = extract_text("data/rag_definition.pdf")
    chunks = chunk_text(text)

    store_embeddings(chunks)

    return {"message": "Embeddings stored in vector DB"}


# -----------------------------
# Vector search
# -----------------------------
@app.get("/search")
def search_chunks(query: str):

    results = search(query)

    return results


# -----------------------------
# Ask question (simple RAG)
# -----------------------------
@app.get("/ask")
def ask_question(question: str):

    results = search(question)

    context = ""

    if results["documents"] and len(results["documents"][0]) > 0:
        context = " ".join(results["documents"][0])

    answer = generate_answer(context, question)

    return {
        "question": question,
        "context": context,
        "answer": answer
    }


# -----------------------------
# RAG Pipeline Optimizer
# -----------------------------
# -----------------------------
# RAG Pipeline Optimizer
# -----------------------------
@app.get("/optimize")
def optimize_rag(question: str):

    results = []

    for config in pipelines:

        print("running pipeline:", config["name"])

        result = run_pipeline(question, config)

        results.append(result)

    # -----------------------------
    # Ground truth (optional)
    # -----------------------------
    expected_answer = None

    # simple inline dataset (you can later move to DB)
    evaluation_dataset = {
        "what is rag": "Retrieval Augmented Generation combines retrieval with LLMs",
        "what is vector database": "A vector database stores embeddings for similarity search",
        "what is chunking": "Chunking splits documents into smaller pieces"
    }

    key = question.lower().strip()

    if key in evaluation_dataset:
        expected_answer = evaluation_dataset[key]

    # -----------------------------
    # Evaluate pipelines
    # -----------------------------
    best_pipeline, reason, best_metrics = evaluate_answers(
        question,
        results,
        expected_answer
    )

    return {
        "question": question,
        "best_pipeline": best_pipeline,
        "reason": reason,
        "best_metrics": best_metrics,
        "pipelines": results
    }


# -----------------------------
# Upload custom document
# -----------------------------
@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    contents = await file.read()

    text = extract_text(contents)

    chunks = chunk_text(text)

    store_embeddings(chunks)

    return {
        "message": "Document indexed successfully",
        "chunks_created": len(chunks)
    }