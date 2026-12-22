import { useEffect, useState } from "react";
import Sidebar from "./components/Sidebar.jsx";
import UploadPanel from "./components/UploadPanel.jsx";
import PredictionPanel from "./components/PredictionPanel.jsx";

const API_BASE_URL = (
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000"
).replace(/\/+$/, "");
const PREDICT_URL = `${API_BASE_URL}/api/predict/`;

export default function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState("");
  const [prediction, setPrediction] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!selectedFile) {
      setPreviewUrl("");
      return;
    }

    const objectUrl = URL.createObjectURL(selectedFile);
    setPreviewUrl(objectUrl);

    return () => {
      URL.revokeObjectURL(objectUrl);
    };
  }, [selectedFile]);

  const handleFileSelect = (file) => {
    if (!file) return;

    const validTypes = ["image/png", "image/jpeg", "image/jpg"];
    if (file.type && !validTypes.includes(file.type)) {
      setError("Error: Please upload a PNG or JPEG image file.");
      return;
    }

    setSelectedFile(file);
    setPrediction(null);
    setError("");
  };

  const handleClassify = async () => {
    if (!selectedFile || isLoading) return;

    setIsLoading(true);
    setPrediction(null);
    setError("");

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      const response = await fetch(PREDICT_URL, {
        method: "POST",
        body: formData,
      });

      let data = {};
      try {
        data = await response.json();
      } catch {
        // Leave data empty if response body isn't JSON
      }

      if (!response.ok) {
        throw new Error(data.error || `HTTP error! status: ${response.status}`);
      }

      if (data.error) {
        throw new Error(data.error);
      }

      setPrediction({
        predictedClass: data.class,
        confidence: data.confidence,
      });
    } catch (err) {
      console.error("Fetch error:", err);
      setError(`Error: ${err.message}. Please try again.`);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <Sidebar />

      <main className="main-content">
        <h1>🧠 Alzheimer&apos;s Stage Classification</h1>

        <div className="container">
          <UploadPanel
            selectedFile={selectedFile}
            previewUrl={previewUrl}
            onFileSelect={handleFileSelect}
          />

          <PredictionPanel
            hasFile={Boolean(selectedFile)}
            isLoading={isLoading}
            prediction={prediction}
            error={error}
            onClassify={handleClassify}
          />
        </div>
      </main>
    </div>
  );
}
