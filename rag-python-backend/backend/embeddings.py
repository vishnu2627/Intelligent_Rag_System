from sentence_transformers import SentenceTransformer

# available embedding models
models = {
    "minilm": SentenceTransformer("all-MiniLM-L6-v2"),
    "bge": SentenceTransformer("BAAI/bge-small-en")
}
def create_embeddings(chunks, model_name="minilm"):

    model = models[model_name]

    embeddings = []
    
    for chunk in chunks:
        vector = model.encode(chunk)
        embeddings.append(vector)

    return embeddings