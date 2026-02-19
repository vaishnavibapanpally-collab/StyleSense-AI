import React, { useState } from "react";
import axios from "axios";

function App() {
  const [form, setForm] = useState({
    occasion: "",
    mood: "",
    budget: "",
    weather: ""
  });

  const [result, setResult] = useState("");

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const getRecommendation = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/recommend",
        form
      );
      setResult(response.data.outfit);
    } catch (error) {
      setResult("Error getting recommendation");
    }
  };

  return (
    <div style={{ textAlign: "center", padding: "50px" }}>
      <h1>✨ StyleSense AI</h1>

      <input
        name="occasion"
        placeholder="Occasion (casual/formal/festive)"
        onChange={handleChange}
      />
      <br /><br />

      <input
        name="mood"
        placeholder="Mood (happy/confident/cool)"
        onChange={handleChange}
      />
      <br /><br />

      <input
        name="budget"
        placeholder="Budget"
        onChange={handleChange}
      />
      <br /><br />

      <input
        name="weather"
        placeholder="Weather"
        onChange={handleChange}
      />
      <br /><br />

      <button onClick={getRecommendation}>
        Generate Outfit
      </button>

      <div style={{ marginTop: "30px" }}>
        <h2>AI Recommendation:</h2>
        <p>{result}</p>
      </div>
    </div>
  );
}

export default App;
