import { useEffect, useState } from "react";
import axios from "axios";

function ExperimentComparison() {

  const [experiments, setExperiments] = useState([]);

  useEffect(() => {

    axios.get("http://localhost:8080/experiments")
      .then(res => {
        console.log(res.data); // DEBUG
        setExperiments(res.data);
      });

  }, []);

  if (!experiments.length) {
    return <h2 style={{ padding: "40px" }}>No data available</h2>;
  }

  return (

    <div style={{ padding: "40px" }}>

      <h1>Experiment Comparison</h1>

      {experiments.map(exp => (

        <div key={exp.id} style={{ marginBottom: "20px" }}>

          <h3>{exp.question}</h3>

          {exp.pipelineResults.map(p => {

            let metrics = {};

            try {
              metrics = typeof p.metrics === "string"
                ? JSON.parse(p.metrics)
                : p.metrics;
            } catch (e) {
              console.error("Metrics parse error", e);
            }

            return (

              <div key={p.id} style={{ marginBottom: "10px" }}>

                <div>
                  <b>{p.pipelineName}</b> |
                  Latency {p.latency} |
                  Score {p.score}
                </div>

                {metrics && (
                  <div style={{ marginLeft: "10px", fontSize: "14px" }}>
                    <div>Relevance: {metrics?.answer_relevance}</div>
                    <div>Faithfulness: {metrics?.faithfulness}</div>
                    <div>Ground Truth: {metrics?.ground_truth}</div>
                    <div>Coverage: {metrics?.coverage}</div>
                  </div>
                )}

              </div>

            );

          })}

        </div>

      ))}

    </div>

  );
}

export default ExperimentComparison;