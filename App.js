import React, { useState } from "react";

function App() {
  const [idea, setIdea] = useState("");
  const [result, setResult] = useState("");

  const callAPI = async (endpoint) => {
    const res = await fetch(`http://127.0.0.1:8000/${endpoint}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ idea }),
    });

    const data = await res.json();
    setResult(data.result);
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>🎬 Scriptoria AI Film Studio</h1>

      <input
        type="text"
        placeholder="Enter Movie Idea..."
        value={idea}
        onChange={(e) => setIdea(e.target.value)}
        style={{ width: "400px", padding: "10px" }}
      />

      <br /><br />

      <div style={{ display: "flex", gap: "10px", flexWrap: "wrap" }}>
        <button onClick={() => callAPI("generate-script")}>🎬 Script</button>
        <button onClick={() => callAPI("generate-characters")}>👥 Characters</button>
        <button onClick={() => callAPI("generate-scenes")}>🎭 Scenes</button>
        <button onClick={() => callAPI("generate-shots")}>🎥 Shot List</button>
        <button onClick={() => callAPI("generate-budget")}>💰 Budget</button>
        <button onClick={() => callAPI("generate-timeline")}>🗓 Timeline</button>
      </div>

      <br />

      <div
        style={{
          background: "#f4f4f4",
          padding: "20px",
          borderRadius: "10px",
          whiteSpace: "pre-wrap",
        }}
      >
        {result}
      </div>
    </div>
  );
}

export default App;



