import { useState } from "react";

export default function UploadPanel({ selectedFile, previewUrl, onFileSelect }) {
  const [isDragging, setIsDragging] = useState(false);

  const handleChange = (event) => {
    const file = event.target.files?.[0];
    if (file) {
      onFileSelect(file);
    }
  };

  const handleDragOver = (event) => {
    event.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (event) => {
    event.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (event) => {
    event.preventDefault();
    setIsDragging(false);
    const file = event.dataTransfer.files?.[0];
    if (file) {
      onFileSelect(file);
    }
  };

  return (
    <section className="column col-1">
      <h2>Upload Your Scan</h2>

      <label
        htmlFor="file-uploader"
        className={`file-label${isDragging ? " dragging" : ""}`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        {selectedFile ? (
          selectedFile.name
        ) : (
          <>
            Drag and drop file here
            <br />
            or
            <br />
            Browse files
          </>
        )}
      </label>
      <input
        type="file"
        id="file-uploader"
        accept="image/png, image/jpeg, image/jpg"
        onChange={handleChange}
      />

      {previewUrl && (
        <img
          id="image-preview"
          src={previewUrl}
          alt="Uploaded MRI Scan"
        />
      )}
    </section>
  );
}
