import { useEffect, useState } from "react";
import { getExperiments } from "../services/api";
import ExperimentCard from "../components/ExperimentCard";

function Dashboard() {

  const [experiments, setExperiments] = useState([]);
  const [loading, setLoading] = useState(true);

  const loadExperiments = async () => {

    try {

      const res = await getExperiments();

      const sorted = res.data.sort(
        (a, b) => new Date(b.createdAt) - new Date(a.createdAt)
      );

      setExperiments(sorted);

    } catch (err) {

      console.error("Failed to fetch experiments:", err);

    }

    setLoading(false);
  };

  useEffect(() => {

    loadExperiments();

  }, []);

  return (

    <div style={{
      maxWidth: "1200px",
      margin: "auto",
      padding: "30px"
    }}>

      <div style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center"
      }}>

        <h1>RAG Optimizer Dashboard</h1>

        <button
          onClick={loadExperiments}
          style={{
            padding: "8px 16px",
            cursor: "pointer"
          }}
        >
          Refresh
        </button>

      </div>

      {loading && <p>Loading experiments...</p>}

      {!loading && experiments.length === 0 && (
        <p>No experiments found</p>
      )}

      {experiments.map(exp => (

        <ExperimentCard
          key={exp.id}
          experiment={exp}
        />

      ))}

    </div>

  );
}

export default Dashboard;