from rank_bm25 import BM25Okapi

#hybrid_search.py
def keyword_search(chunks, query):

    tokenized_chunks = [chunk.split(" ") for chunk in chunks]

    bm25 = BM25Okapi(tokenized_chunks)

    tokenized_query = query.split(" ")

    scores = bm25.get_scores(tokenized_query)

    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    top_chunks = [chunk for chunk, score in ranked[:3]]

    return top_chunks