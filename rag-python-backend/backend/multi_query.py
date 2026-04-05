from backend.llm import generate_answer


def generate_queries(question):

    prompt = f"""
Generate 3 different search queries for retrieving documents.

Question: {question}

Return each query on a new line.
"""

    response = generate_answer("", prompt)

    queries = response.split("\n")

    queries = [q.strip() for q in queries if q.strip()]

    return queries[:2]