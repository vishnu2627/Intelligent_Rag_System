import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer
} from "recharts";

function ExperimentCard({ experiment }) {

  if (!experiment) return null;

  return (
    <div
      style={{
        border: "1px solid #e5e7eb",
        padding: "24px",
        marginBottom: "30px",
        borderRadius: "10px",
        background: "white",
        boxShadow: "0 2px 6px rgba(0,0,0,0.05)"
      }}
    >

      <h3 style={{ marginBottom: "10px" }}>
        Question: {experiment.question}
      </h3>

      <p style={{ color: "green", fontWeight: "bold" }}>
        Best Pipeline: {experiment.bestPipeline}
      </p>

      <p style={{ marginTop: "10px", color: "#444" }}>
          <b>Why Best:</b> {experiment.reason || "Not available"}
      </p>

      {experiment.bestMetrics && (
  <div style={{ marginTop: "10px" }}>
    <b>Best Pipeline Metrics:</b>

    {(() => {
      let m = {};

      try {
        m = typeof experiment.bestMetrics === "string"
          ? JSON.parse(experiment.bestMetrics)
          : experiment.bestMetrics;
      } catch (e) {
        console.error("Metrics parse error", e);
      }

      return (
        <div style={{ marginLeft: "10px" }}>
          <div>Relevance: {m?.answer_relevance}</div>
          <div>Faithfulness: {m?.faithfulness}</div>
          <div>Ground Truth: {m?.ground_truth}</div>
          <div>Coverage: {m?.coverage}</div>
        </div>
      );
    })()}
  </div>
)}

      <p style={{ marginBottom: "20px", color: "#555" }}>
        Date: {new Date(experiment.createdAt).toLocaleString()}
      </p>

      {/* SCORE CHART */}

      <h4 style={{ marginBottom: "10px" }}>Pipeline Score</h4>

      <ResponsiveContainer width="100%" height={250}>
        <BarChart data={experiment.pipelineResults}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="pipelineName" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="score" fill="#10b981" />
        </BarChart>
      </ResponsiveContainer>

      {/* LATENCY CHART */}

      <h4 style={{ marginTop: "30px", marginBottom: "10px" }}>
        Pipeline Latency
      </h4>

      <ResponsiveContainer width="100%" height={250}>
        <BarChart data={experiment.pipelineResults}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="pipelineName" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="latency" fill="#6366f1" />
        </BarChart>
      </ResponsiveContainer>

    </div>
  );
}

export default ExperimentCard;