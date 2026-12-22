export default function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="about-box">
        <h3>About This Project</h3>
        <p>
          This app demonstrates a fine-tuned EfficientNetB0 model for a
          megaproject. The model was trained on the &apos;Best Alzheimer&apos;s
          MRI Dataset&apos; to classify scans into four stages.
        </p>
      </div>
      <br />
      <h3>Model</h3>
      <p>EfficientNetB0 (Fine-Tuned)</p>
      <h3>Accuracy</h3>
      <p>~99.30% (on test set)</p>
    </aside>
  );
}
