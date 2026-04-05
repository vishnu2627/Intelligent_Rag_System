import requests

SPRING_API = "http://localhost:8080/experiments"

def send_experiment(question, best_pipeline, pipelines):

    payload = {
        "question": question,
        "bestPipeline": best_pipeline,
        "pipelines": []
    }

    for p in pipelines:

        payload["pipelines"].append({
            "pipelineName": p.get("pipeline"),
            "chunkSize": p.get("chunk_size"),
            "embeddingModel": p.get("embedding_model"),
            "searchType": p.get("search_type"),
            "latency": p.get("latency_seconds"),
            "score": p.get("score"),
            "contextLength": p.get("context_length")
        })

    try:
        requests.post(SPRING_API, json=payload)
    except Exception as e:
        print("Spring Boot connection failed:", e)