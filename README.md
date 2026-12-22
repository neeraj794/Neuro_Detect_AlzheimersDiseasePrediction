# 🧠 NeuroDetect: Early Detection of Alzheimer's Disease

An end-to-end Deep Learning application for the 4-class classification of Alzheimer's Disease using MRI scans.

## 📜 Project Overview

This project presents a robust system for automating the diagnosis of Alzheimer's Disease stages from 2D MRI scans. It utilizes a decoupled Client-Server architecture, featuring a **Django (Django REST Framework)** backend for model inference and a responsive **React (Vite)** frontend for the user interface.

The core of the system is a fine-tuned EfficientNetB0 model, which achieved a state-of-the-art accuracy of 99.30%, outperforming other architectures like ResNet50 and DenseNet121 in a rigorous comparative study.

## 🔍 Key Features

- **Multi-Class Classification**: Detects 4 stages: Non-Demented, Very Mild, Mild, and Moderate Demented.
- **High Accuracy**: Powered by a fine-tuned EfficientNetB0 model (99.30% Test Accuracy).
- **Decoupled Architecture**: Separate Django REST API (Backend) and React + Vite SPA (Frontend).
- **Real-Time Predictions**: Instant classification with confidence scores.
- **User-Friendly UI**: Drag-and-drop file upload with a modern dark-mode interface.

## 📊 Model Performance (Comparative Analysis)

We trained and evaluated four different architectures on the Kaggle Alzheimer's MRI Dataset.

| Model | Type | Test Accuracy | F1-Score | Status |
| :--- | :--- | :--- | :--- | :--- |
| EfficientNetB0 | Transfer Learning | 99.30% | 0.99 | 🏆 Champion |
| Custom CNN | Built from Scratch | 91.60% | 0.91 | Baseline |
| ResNet50 | Transfer Learning | 83.10% | 0.82 | Overfitting |
| DenseNet121 | Transfer Learning | 73.20% | 0.72 | Poor Generalization |

## 🛠️ Tech Stack

- **Deep Learning**: TensorFlow, Keras
- **Backend**: Django, Django REST Framework, django-cors-headers, Pillow, NumPy, Gunicorn
- **Frontend**: React 19, Vite, JavaScript (ES6), CSS3
- **Tools**: VS Code, Anaconda, Kaggle Kernels

## ⚙️ Installation & Setup Guide

Since the trained model file and the dataset are too large for GitHub, you must download them separately to run this project.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Download the Model

You need the trained `.keras` file for the backend to work.

- **Download Link**: https://www.kaggle.com/code/neeraj32136/alzheimer-s-classification-using-cnn-updated
- **Place the file**: Move `alzheimers_efficientnet_model.keras` into the `backend/` folder.

### 3. Environment Setup (Django Backend)

It is recommended to use Python 3.10 or 3.11 (for full TensorFlow compatibility).

```bash
# Navigate to backend
cd backend

# Create virtual environment (Optional but recommended)
python -m venv venv
# Windows: .\venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Environment Setup (React Frontend)

Requires Node.js 18+.

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install
```

Optionally copy `.env.example` to `.env` if your Django API runs on a different host/port:

```env
VITE_API_URL=http://127.0.0.1:8000
```

### 5. Run the Application

**Terminal 1: Start the Django Backend API**

```bash
cd backend
python manage.py runserver 0.0.0.0:8000
```

The API will be available at `http://127.0.0.1:8000` (health check: `GET /api/health/`, prediction: `POST /api/predict/` or legacy `POST /predict`).

**Terminal 2: Start the React Frontend**

```bash
cd frontend
npm run dev
```

Open `http://localhost:5173` in your browser.

## 🚀 Usage

1. Open the React web app in your browser (`http://localhost:5173`).
2. Drag and drop an MRI scan image (`.jpg` or `.png`) into the upload box (or click to browse).
3. Click the **Classify Scan** button.
4. View the predicted stage and the model's confidence score.

## 📂 Project Structure

```text
├── backend/
│   ├── alzheimers_efficientnet_model.keras   # Trained Keras model (gitignored)
│   ├── manage.py                             # Django management CLI
│   ├── requirements.txt                      # Python dependencies
│   ├── neurodetect_backend/                  # Django project configuration
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   └── predictor/                            # Inference API Django app
│       ├── apps.py
│       ├── model_service.py                  # Keras model loader & predictor
│       ├── views.py                          # /api/health/ and /api/predict/
│       ├── urls.py
│       └── tests.py                          # API unit tests
│
├── frontend/
│   ├── index.html                            # Vite HTML entry
│   ├── package.json                          # Node/React dependencies
│   ├── vite.config.js                        # Vite configuration
│   ├── .env.example                          # Optional API URL override
│   └── src/
│       ├── main.jsx                          # React entry point
│       ├── App.jsx                           # Main application state & API call
│       ├── index.css                         # Dark mode styling
│       └── components/
│           ├── Sidebar.jsx
│           ├── UploadPanel.jsx
│           └── PredictionPanel.jsx
│
├── .gitignore
└── README.md
```

## 🔮 Future Scope

- Integration of 3D Volumetric MRI analysis.
- Adding Explainable AI (Grad-CAM) heatmaps to the UI to show doctors where the model is looking.
- Deploying the system to the cloud (AWS/Azure).

## 📜 Credits

- **Dataset**: Kaggle - Best Alzheimer's MRI Dataset
- **Base Papers**: Chugh, L. (2023) "Addressing data scarcity and class imbalance in Alzheimer's".
