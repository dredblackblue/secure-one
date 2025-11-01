import React, { useState, useEffect } from "react";
import "./Dashboard2.css";

function Dashboard2() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [activeMenu, setActiveMenu] = useState("Upload");
  const [selectedPlugins, setSelectedPlugins] = useState([]);
  const [sourceType, setSourceType] = useState("Dropped"); // NEW: default
  const [files, setFiles] = useState([]);
  const [loading, setLoading] = useState(false);
  const [extractModalOpen, setExtractModalOpen] = useState(false);
  const [reportModalOpen, setReportModalOpen] = useState(false);
  const [caseId, setCaseId] = useState("");


  // ✅ On mount, load selections from Flask or localStorage
  // ✅ On mount, load selections and generate Case ID
  useEffect(() => {
    // --- Load saved selections ---
    const loadSelections = async () => {
      try {
        const res = await fetch("http://localhost:5049/load-selections");
        const data = await res.json();
        if (data.sourceType) setSourceType(data.sourceType);
        if (data.plugins) setSelectedPlugins(data.plugins);
      } catch (err) {
        // fallback to localStorage if backend not yet called
        const saved = JSON.parse(localStorage.getItem("userSelections"));
        if (saved) {
          setSourceType(saved.sourceType);
          setSelectedPlugins(saved.plugins);
        }
      }
    };

    // --- Generate or load Case ID ---
    const loadCaseId = async () => {
      try {
        const res = await fetch("http://localhost:5049/generate-case");
        const data = await res.json();
        setCaseId(data.case_id);
        sessionStorage.setItem("caseId", data.case_id);
      } catch (err) {
        console.warn("⚠️ Could not reach backend, loading saved case ID");
        const saved = sessionStorage.getItem("caseId");
        if (saved) setCaseId(saved);
        else setCaseId("CASE-LOCAL-" + Date.now()); // fallback local ID
      }
    };

    // --- Call both on mount ---
    loadSelections();
    loadCaseId();

    // --- Generate matrix background ---
    const matrixElement = document.getElementById("matrix-code");
    if (matrixElement) {
      matrixElement.textContent = generateMatrixText();
    }
  }, []);


  // ✅ Generate background matrix
  const generateMatrixText = () => {
    const chars =
      "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789アァカサタナハマヤャラワ...";
    let text = "";
    for (let i = 0; i < 8000; i++) {
      text += chars.charAt(Math.floor(Math.random() * chars.length)) + " ";
    }
    return text;
  };

  // ✅ Save user selections persistently
  const saveSelections = async (updated = {}) => {
    const selections = {
      sourceType,
      plugins: selectedPlugins,
      ...updated,
    };
    localStorage.setItem("userSelections", JSON.stringify(selections));
    try {
      await fetch("http://localhost:5049/save-selections", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(selections),
      });
    } catch {
      console.warn("Flask backend not reachable – using localStorage only");
    }
  };

  const handlePluginSelect = (plugin) => {
    const updated =
      selectedPlugins.includes(plugin)
        ? selectedPlugins.filter((p) => p !== plugin)
        : [...selectedPlugins, plugin];
    setSelectedPlugins(updated);
    saveSelections({ plugins: updated });
  };

  const handleSourceSelect = (type) => {
    setSourceType(type);
    saveSelections({ sourceType: type });
  };

  // ✅ File upload logic
  const handleFileUpload = async (e) => {
    const uploaded = Array.from(e.target.files);
    setFiles(uploaded);
    const formData = new FormData();
    uploaded.forEach((file) => formData.append("files", file));

    try {
      const res = await fetch("http://localhost:5049/upload", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      console.log(data.message);
    } catch {
      alert("File upload failed ❌");
    }
  };

  // ✅ Generate report & pass data to backend for analysis
  const handleGenerateReport = async () => {
    await saveSelections();
    try {
      const res = await fetch("http://localhost:5049/analyze", {
        method: "POST",
      });
      const data = await res.json();
      alert(data.message || "Analysis complete ✅");
    } catch {
      alert("Analysis failed ❌");
    }
    setReportModalOpen(true);
  };

  const plugins = [
    "Audio Plugin",
    "SMS Plugin",
    "Malware Plugin",
    "Whatsapp Chat Plugin",
    "Call Plugin",
    "Image Plugin",
    "APK Plugin",
  ];

  return (
    <div className="dashboard2-body">
      <div className="background-effects">
        <div className="matrix-code" id="matrix-code"></div>
      </div>

      <div className="dashboard-container">
        {/* Sidebar */}
        <aside className={`sidebar ${sidebarOpen ? "open" : ""}`}>
          <div className="sidebar-inner">
            <h2 className="sidebar-title">FORENSIC DASHBOARD</h2>
            <nav className="sidebar-menu">
              {["Upload", "Reports", "Settings"].map((item) => (
                <button
                  key={item}
                  onClick={() => setActiveMenu(item)}
                  className={`sidebar-btn ${
                    activeMenu === item ? "active" : ""
                  }`}
                >
                  {item}
                </button>
              ))}
            </nav>
            <footer className="sidebar-footer">© 2025 ReportGen</footer>
          </div>
        </aside>

        {/* Main content */}
        <main className="main-content">
          <div className="topbar">
            <button
              className="menu-toggle md:hidden"
              onClick={() => setSidebarOpen(!sidebarOpen)}
            >
            
              ☰
            </button>
            <div className="case-id">🧩 Case ID: {caseId}</div>
            <h3 className="menu-heading">{activeMenu}</h3>
            <div className="user-badge">IV</div>
          </div>

          {/* Data Source Selector */}
          <section className="section text-center">
            <h3 className="section-title">Choose Data Source</h3>
            <div className="source-options">
              {["Extracted", "Dropped"].map((type) => (
                <button
                  key={type}
                  onClick={() => handleSourceSelect(type)}
                  className={`hacker-btn ${
                    sourceType === type ? "active" : "secondary"
                  }`}
                >
                  <span>{type}</span>
                </button>
              ))}
            </div>
          </section>

          {/* Upload Section */}
          {sourceType === "Dropped" && (
            <section className="section">
              <h3 className="section-title">Upload Files / Images</h3>
              <div className="file-upload-area">
                <p>Drag & drop or click to upload</p>
                <input type="file" multiple onChange={handleFileUpload} />
              </div>
              {files.length > 0 && (
                <div className="file-grid">
                  {files.map((file, idx) => (
                    <div key={idx} className="file-chip">
                      📄 {file.name}
                    </div>
                  ))}
                </div>
              )}
            </section>
          )}

          {/* Extract Section */}
          <section className="section text-center">
            <h3 className="section-title">Extract Data</h3>
            <p>Click below to begin the extraction process</p>

            <button
              onClick={() => setExtractModalOpen(true)}
              className="hacker-btn"
            >
              <span>Extract Data</span>
            </button>

            {/* Extraction Modal */}
            {extractModalOpen && (
              <div className="modal-overlay">
                <div className="modal-content text-left">
                  <h3>🧩 Extraction Instructions</h3>
                  <p>
                    Please ensure all files to be analyzed are uploaded. <br />
                    When ready, click <b>Run Extraction</b> to execute the
                    Python backend and process your files.
                  </p>

                  <div className="modal-buttons">
                    <button
                      onClick={async () => {
                        try {
                          setLoading(true);
                          const response = await fetch(
                            "http://localhost:50/run-extract",
                            {
                              method: "POST",
                            }
                          );
                          const data = await response.json();
                          alert(data.message || "Extraction completed ✅");
                        } catch (err) {
                          alert("Error during extraction ❌");
                        } finally {
                          setLoading(false);
                        }
                      }}
                      className="hacker-btn"
                      disabled={loading}
                    >
                      <span>{loading ? "Running..." : "Run Extraction"}</span>
                    </button>
                    <button
                      onClick={() => setExtractModalOpen(false)}
                      className="hacker-btn secondary"
                    >
                      <span>Close</span>
                    </button>
                  </div>
                </div>
              </div>
            )}
          </section>

          {/* Plugin Selection */}
          <section className="section">
            <div className="flex justify-between items-center mb-3">
              <h3 className="section-title">Select Plugin Modules</h3>
              <span className="text-sm">
                Selected: {selectedPlugins.length}
              </span>
            </div>
            <div className="plugin-grid">
              {plugins.map((plugin) => (
                <label
                  key={plugin}
                  onClick={() => handlePluginSelect(plugin)}
                  className={`plugin-label ${
                    selectedPlugins.includes(plugin)
                      ? "plugin-selected"
                      : ""
                  }`}
                >
                  <input
                    type="checkbox"
                    checked={selectedPlugins.includes(plugin)}
                    readOnly
                  />
                  {plugin}
                </label>
              ))}
            </div>
          </section>

          {/* Generate Report */}
          <section className="section text-center">
            <button onClick={handleGenerateReport} className="hacker-btn w-full">
              <span>Generate Report</span>
            </button>
          </section>
        </main>

        {/* Report Modal */}
        {reportModalOpen && (
          <div className="modal-overlay">
            <div className="modal-content">
              <h3>✅ Report Generated</h3>
              <p>Your report has been generated successfully.</p>
              <button
                onClick={() => setReportModalOpen(false)}
                className="hacker-btn"
              >
                <span>Close</span>
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default Dashboard2;
