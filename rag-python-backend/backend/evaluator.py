from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine(a, b):
    return util.cos_sim(a, b).item()

def evaluate_answers(question, pipelines, expected_answer=None):

    question_emb = model.encode(question)

    if expected_answer:
        expected_emb = model.encode(expected_answer)

    for p in pipelines:

        answer = p.get("answer", "")
        context = p.get("context", "")
        latency = p.get("latency_seconds", 0)

        # 🚨 FAILURE DETECTION
        if not answer.strip():
            p["score"] = -1
            p["metrics"] = {
                "answer_relevance": 0,
                "faithfulness": 0,
                "ground_truth": 0,
                "coverage": 0,
                "latency": latency
            }
            continue

        answer_emb = model.encode(answer)

        # -----------------------------
        # 1. Answer Relevance
        # -----------------------------
        answer_relevance = cosine(question_emb, answer_emb)

        # -----------------------------
        # 2. Faithfulness
        # -----------------------------
        if context.strip():
            context_emb = model.encode(context[:1000])
            faithfulness = cosine(answer_emb, context_emb)
        else:
            faithfulness = 0

        # -----------------------------
        # 3. Ground Truth
        # -----------------------------
        if expected_answer:
            gt_score = cosine(answer_emb, expected_emb)
        else:
            gt_score = 0

        # -----------------------------
        # 4. Coverage (improved)
        # -----------------------------
        coverage = min(len(context.split()) / 200, 1)

        # -----------------------------
        # 5. Latency penalty (better scaling)
        # -----------------------------
        latency_penalty = min(latency / 2, 1)

        # -----------------------------
        # ✅ NEW BALANCED SCORE
        # -----------------------------
        score = (
            answer_relevance * 4 +     # ↑ more weight
            faithfulness * 5 +         # ↑ most important
            gt_score * 3 +             # ↓ reduced
            coverage * 1 -
            latency_penalty * 2
        )

        p["metrics"] = {
            "answer_relevance": round(answer_relevance, 3),
            "faithfulness": round(faithfulness, 3),
            "ground_truth": round(gt_score, 3),
            "coverage": round(coverage, 3),
            "latency": round(latency, 2)
        }

        p["score"] = round(score, 3)

    best = max(pipelines, key=lambda x: x["score"])

    best_reason = (
        f"High faithfulness ({best['metrics']['faithfulness']}), "
        f"good relevance ({best['metrics']['answer_relevance']}), "
        f"balanced latency"
    )

    return best["pipeline"], best_reason, best["metrics"]