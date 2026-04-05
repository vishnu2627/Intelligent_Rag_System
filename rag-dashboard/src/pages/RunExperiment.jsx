import { useState } from "react";
import axios from "axios";

function RunExperiment() {

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);

  const run = async () => {

  if (!question.trim()) {
    alert("Please enter a question");
    return;
  }

  setLoading(true);

  try {

    const res = await axios.get(
      "http://localhost:8000/optimize",
      { params: { question } }
    );

    // convert FastAPI response → Spring Boot format
    const formattedData = {
      question: res.data.question,
      bestPipeline: res.data.best_pipeline,

      reason: res.data.reason,
      bestMetrics: JSON.stringify(res.data.best_metrics),
      
      pipelines: res.data.pipelines.map(p => ({
        pipeline: p.pipeline,
        chunk_size: p.chunk_size,
        latency_seconds: p.latency_seconds,
        score: p.score,
        embedding_model: p.embedding_model || null,
        search_type: p.search_type || null,
        metrics: JSON.stringify(p.metrics || {})
      }))
    };

    await axios.post(
      "http://localhost:8080/experiments",
      formattedData
    );

    alert("Experiment completed");

    window.location.href = "/";

  } catch (error) {

    console.error("Experiment failed:", error);

    if (error.response) {
      console.error("Backend response:", error.response.data);
    }

    alert("Experiment failed. Check console.");

  }

  setLoading(false);
};

  return (

    <div style={{
      maxWidth: "1000px",
      margin: "auto",
      padding: "40px"
    }}>

      <h1 style={{
        fontSize: "42px",
        marginBottom: "20px"
      }}>
        Run RAG Experiment
      </h1>

      <div style={{
        display: "flex",
        gap: "10px"
      }}>

        <input
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask a question about your knowledge base..."
          style={{
            flex: 1,
            padding: "12px",
            fontSize: "16px",
            border: "1px solid #ccc",
            borderRadius: "6px"
          }}
        />

        <button
          onClick={run}
          disabled={loading}
          style={{
            padding: "12px 24px",
            fontSize: "16px",
            background: "#1e293b",
            color: "white",
            border: "none",
            borderRadius: "6px",
            cursor: "pointer"
          }}
        >

          {loading ? "Running..." : "Run"}

        </button>

      </div>

    </div>

  );
}

export default RunExperiment;