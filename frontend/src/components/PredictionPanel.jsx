function getSeverityClass(predictedClass) {
  if (predictedClass === "NonDemented") {
    return "info";
  }
  if (
    predictedClass === "VeryMildDemented" ||
    predictedClass === "MildDemented"
  ) {
    return "warning";
  }
  return "error";
}

export default function PredictionPanel({
  hasFile,
  isLoading,
  prediction,
  error,
  onClassify,
}) {
  const confidencePercent = prediction
    ? (prediction.confidence * 100).toFixed(2)
    : "0.00";

  return (
    <section className="column col-2">
      <h2>Prediction</h2>
      <button
        id="classify-btn"
        type="button"
        disabled={!hasFile || isLoading}
        onClick={onClassify}
      >
        {isLoading ? "Classifying..." : "Classify Scan"}
      </button>

      {prediction && !isLoading && (
        <div id="results-area">
          <div
            className={`prediction-box ${getSeverityClass(
              prediction.predictedClass
            )}`}
          >
            {prediction.predictedClass}
          </div>
          <p className="confidence-text">Confidence: {confidencePercent}%</p>
          <div className="progress-bar-container">
            <div
              id="progress-bar-fill"
              style={{ width: `${confidencePercent}%` }}
            >
              {confidencePercent}%
            </div>
          </div>
        </div>
      )}

      {isLoading && <div id="spinner" aria-label="Classifying scan" />}

      {!hasFile && !isLoading && !prediction && !error && (
        <p id="default-text">Please upload an image to be classified.</p>
      )}

      {error && !isLoading && <p id="error-text">{error}</p>}
    </section>
  );
}
