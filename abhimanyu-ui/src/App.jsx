import React, { useState, useEffect } from "react";
import axios from "axios";
import { Shield, Zap, Terminal, Search, Activity } from "lucide-react";

function App() {
  const [target, setTarget] = useState("");
  const [results, setResults] = useState([]);
  const [isDeploying, setIsDeploying] = useState(false);

  // Poll the database for new AI reports every 3 seconds
  const fetchResults = async () => {
    try {
      const res = await axios.get("http://localhost:8000/api/results");
      setResults(res.data);
    } catch (e) {
      console.log("Nerve Center polling for intelligence...");
    }
  };

  useEffect(() => {
    fetchResults(); // Initial fetch
    const interval = setInterval(fetchResults, 3000);
    return () => clearInterval(interval);
  }, []);

  const handleDeploy = async () => {
    if (!target) return;
    setIsDeploying(true);
    try {
      await axios.post("http://localhost:8000/api/scan", { url: target });
      alert("Mission Deployed! Monitoring for AI analysis...");
    } catch (e) {
      alert("ERROR: Nerve Center unreachable. Ensure Terminal 2 (FastAPI) is active.");
    }
    setIsDeploying(false);
  };

  return (
    <div style={{ backgroundColor: "#09090b", minHeight: "100vh", color: "white", padding: "40px", fontFamily: "monospace" }}>
      {/* Header Section */}
      <header style={{ borderBottom: "1px solid #27272a", display: "flex", alignItems: "center", gap: "10px", paddingBottom: "20px" }}>
        <Shield color="#dc2626" size={32} />
        <h1 style={{ margin: 0, letterSpacing: "2px" }}>
          ABHIMANYU <span style={{ color: "#dc2626" }}>CORE</span>
        </h1>
      </header>

      {/* Main Grid Layout */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 2fr", gap: "30px", marginTop: "40px" }}>
        
        {/* Left: Control Panel (Target Acquisition) */}
        <section style={{ background: "#18181b", padding: "20px", border: "1px solid #27272a", borderRadius: "8px", height: "fit-content" }}>
          <h3 style={{ fontSize: "12px", color: "#a1a1aa", display: "flex", alignItems: "center", gap: "8px", marginBottom: "15px" }}>
            <Search size={14} /> TARGET ACQUISITION
          </h3>
          <input 
            style={{ width: "100%", background: "black", border: "1px solid #3f3f46", color: "#22c55e", padding: "12px", boxSizing: "border-box", outline: "none", borderRadius: "4px" }}
            value={target} 
            onChange={(e) => setTarget(e.target.value)} 
            placeholder="https://testfire.net" 
          />
          <button 
            onClick={handleDeploy} 
            disabled={isDeploying}
            style={{ width: "100%", background: "#dc2626", color: "white", marginTop: "15px", padding: "12px", border: "none", fontWeight: "bold", cursor: "pointer", display: "flex", alignItems: "center", justifyContent: "center", gap: "10px", borderRadius: "4px" }}
          >
            {isDeploying ? <Activity className="animate-spin" size={16}/> : <Zap size={16}/>}
            {isDeploying ? "AGENT ACTIVE..." : "DEPLOY AGENT"}
          </button>
        </section>

        {/* Right: Intelligence Report Feed (Strategic Briefs) */}
        <section style={{ background: "#18181b", padding: "25px", border: "1px solid #27272a", borderRadius: "8px" }}>
          <h3 style={{ fontSize: "14px", color: "#a1a1aa", marginBottom: "20px", display: "flex", alignItems: "center", gap: "10px" }}>
            <Terminal size={18} /> INTELLIGENCE REPORT FEED
          </h3>
          
          <div style={{ maxHeight: "600px", overflowY: "auto", paddingRight: "10px" }}>
            {results.length === 0 ? (
              <p style={{ color: "#52525b", fontStyle: "italic" }}>Awaiting mission data. Deploy an agent to begin reconnaissance...</p>
            ) : (
              results.map((r) => (
                <div key={r.id} style={{ backgroundColor: "#09090b", padding: "20px", marginBottom: "20px", border: "1px solid #3f3f46", borderRadius: "4px", borderLeft: "4px solid #dc2626" }}>
                  <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "15px", borderBottom: "1px solid #27272a", paddingBottom: "10px" }}>
                    <span style={{ color: "#dc2626", fontWeight: "bold", textTransform: "uppercase", fontSize: "12px" }}>
                      TARGET: {r.url}
                    </span>
                    <span style={{ color: "#52525b", fontSize: "11px" }}>
                      {new Date().toLocaleTimeString()}
                    </span>
                  </div>
                  
                  {/* whitespace-pre-wrap ensures AI's formatting (bullet points/newlines) is preserved */}
                  <p style={{ fontSize: "14px", color: "#d1d1d6", lineHeight: "1.8", whiteSpace: "pre-wrap", margin: 0 }}>
                    {r.summary}
                  </p>
                </div>
              ))
            )}
          </div>
        </section>

      </div>
    </div>
  );
}

export default App;