import chromadb
from backend.embeddings import create_embeddings

client = chromadb.Client()

collection_name = "rag_collection"


def get_collection():
    return client.get_or_create_collection(collection_name)


def reset_collection():
    try:
        client.delete_collection(collection_name)
    except:
        pass

    return client.get_or_create_collection(collection_name)


def store_embeddings(chunks, model_name="minilm"):

    collection = reset_collection()

    embeddings = create_embeddings(chunks, model_name)

    for i, chunk in enumerate(chunks):

        collection.add(
            ids=[str(i)],
            embeddings=[embeddings[i]],
            documents=[chunk]
        )


def search(query, model_name="minilm"):

    collection = get_collection()

    query_embedding = create_embeddings([query], model_name)[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results