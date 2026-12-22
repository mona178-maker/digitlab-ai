# DigitLab AI

### Your Handwriting. Decoded by AI.

DigitLab AI is a handwritten digit recognition application powered by a Convolutional Neural Network (CNN). It allows users to draw digits or upload handwritten images and receive predictions with confidence scores and probability visualizations.

The project combines machine learning, deep learning, image preprocessing, backend API development, and an interactive React frontend.

---

## Live Demo

- [Launch DigitLab AI](https://digitlab-ai.netlify.app)
- [FastAPI Documentation](https://digitlab-ai-api.onrender.com/docs)
- [Backend Health Check](https://digitlab-ai-api.onrender.com/health)

| Component | Hosting Platform |
|---|---|
| Frontend | Netlify |
| Backend | Render |
| Source Code | GitHub |

> The backend uses Render's free hosting tier. The first prediction after a period of inactivity may take 50 seconds or longer because the server needs to start.

---

## Features

- **Handwritten Digit Recognition:** Recognizes digits from 0 to 9 using a trained CNN.
- **Interactive Drawing Canvas:** Draw digits directly in the application.
- **Image Upload:** Supports PNG and JPG images.
- **Image Preprocessing:** Converts images to grayscale, corrects background polarity, crops and centers digits, and normalizes pixel values.
- **Prediction Results:** Displays predicted digits and model confidence.
- **Probability Visualization:** Shows prediction probabilities across all ten digit classes.
- **Processed Image Preview:** Displays the preprocessed 28 × 28 input image.
- **Model Insights:** Visualizes model performance.
- **Evaluation System:** Tests the model against an additional collection of handwritten samples.
- **Input Validation:** Detects blank images and excessively filled inputs.
- **Cloud Deployment:** Accessible online without local installation.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Languages | Python, JavaScript |
| Frontend | React, Vite |
| Styling | Tailwind CSS, CSS |
| Icons | Lucide React |
| Charts | Recharts |
| Backend | FastAPI |
| API Server | Uvicorn |
| Deep Learning | TensorFlow, Keras |
| Model Architecture | CNN |
| Image Processing | Pillow, NumPy |
| Machine Learning | Scikit-learn |
| Data Analysis | Pandas |
| Visualization | Matplotlib |
| Dataset | MNIST |
| Original Prototype | Streamlit |
| Version Control | Git, GitHub |
| Frontend Hosting | Netlify |
| Backend Hosting | Render |
| Development Environment | VS Code |

---

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend - Netlify]
    B --> C[FastAPI Backend - Render]
    C --> D[Image Preprocessing]
    D --> E[Trained CNN Model]
    E --> F[Prediction and Probabilities]
    F --> B
```

The React frontend sends an image to the FastAPI backend through a REST API. The backend preprocesses the image, performs inference using the trained CNN, and returns the prediction results as JSON.

---

## Model Architecture

DigitLab AI uses a Convolutional Neural Network trained on the MNIST handwritten digit dataset.

The model architecture consists of:

1. Input Layer — 28 × 28 × 1
2. Conv2D — 32 filters
3. MaxPooling2D
4. Conv2D — 64 filters
5. MaxPooling2D
6. Flatten Layer
7. Dense Layer — 64 neurons
8. Softmax Output Layer — 10 classes

The output layer generates probabilities for each digit from 0 to 9.

---

## Model Performance

### MNIST Test Dataset

| Metric | Result |
|---|---:|
| CNN Test Accuracy | 98.72% |
| Test Images | 10,000 |
| Input Resolution | 28 × 28 |
| Output Classes | 10 |

### Additional Handwritten Evaluation

The trained model was evaluated using 50 independently created handwritten digit samples.

| Metric | Result |
|---|---:|
| Total Samples | 50 |
| Correct Predictions | 46 |
| Incorrect Predictions | 4 |
| Evaluation Accuracy | 92% |
| Average Confidence | 94.76% |

The additional evaluation is a preliminary test using a small, manually collected dataset. Its accuracy should not be interpreted as a general real-world performance guarantee.

---

## Project Structure

```text
digitlab-ai/
│
├── .streamlit/
│   └── config.toml
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── evaluations/
│   ├── dataset/
│   ├── results/
│   └── evaluate.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── models/
│   └── mnist_cnn.keras
│
├── notebooks/
│   ├── dataset_exploration.ipynb
│   ├── deep_learning.ipynb
│   └── model_experiments.ipynb
│
├── src/
│   ├── prediction.py
│   └── preprocessing.py
│
├── ui/
│   ├── drawing_canvas.py
│   └── styles.css
│
├── app.py
├── requirements.txt
└── README.md
```

The original Streamlit prototype and training notebooks are retained for reference. The deployed application uses React and FastAPI.

---

## Installation and Setup

### Prerequisites

- Python 3.14
- Node.js 24 and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/mona178-maker/digitlab-ai.git
cd digitlab-ai
```

### 2. Create a Python Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

```bash
python -m pip install -r backend/requirements.txt
```

### 4. Start the FastAPI Backend

From the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Install Frontend Dependencies

Open another terminal:

```bash
cd frontend
npm ci
```

### 6. Start the React Application

```bash
npm run dev
```

Open the application:

```text
http://localhost:5173
```

The trained CNN is included in the repository. Retraining is not required to run the application.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Backend and model health |
| POST | `/predict` | Handwritten digit prediction |

The `/predict` endpoint accepts an uploaded image using multipart form data and returns:

- `predicted_digit` — Predicted digit from 0 to 9.
- `confidence` — Model confidence between 0 and 1.
- `probabilities` — Probability distribution for all ten classes.
- `processed_image` — Base64-encoded preprocessed PNG image.

---

## Image Preprocessing Pipeline

Before prediction, input images undergo the following operations:

1. Convert the image to grayscale.
2. Detect blank or uniform images.
3. Detect and correct background polarity.
4. Identify foreground pixels.
5. Validate foreground coverage.
6. Remove unnecessary empty margins.
7. Resize while preserving aspect ratio.
8. Center the digit on a 28 × 28 black canvas.
9. Normalize pixel values between 0 and 1.
10. Pass the processed image to the CNN.

---

## Model Evaluation

Install the additional evaluation dependencies:

```bash
python -m pip install scikit-learn pandas matplotlib
```

Run the evaluation script from the project root:

```bash
python -m evaluations.evaluate
```

The script automatically evaluates the images stored in the digit-specific folders.

Generated evaluation outputs:

- `predictions.csv` — Individual prediction results.
- `classification_report.txt` — Precision, recall, F1-score and accuracy.
- `confusion_matrix.png` — Visualization of correct and incorrect predictions.

---

## Deployment Configuration

### Backend — Render

- Build command: `pip install -r backend/requirements.txt`
- Start command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

### Frontend — Netlify

- Base directory: `frontend`
- Build command: `npm run build`
- Publish directory: `dist`
- Environment variable:

```text
VITE_API_URL=https://digitlab-ai-api.onrender.com
```

---

## Known Limitations

- The model recognizes single handwritten digits only.
- Unusual handwriting styles may lead to incorrect predictions.
- High model confidence does not guarantee a correct prediction.
- The custom evaluation dataset contains only 50 samples.
- Render's free hosting tier may cause cold-start delays after inactivity.

---

## Future Improvements

- Expand the handwritten evaluation dataset.
- Improve recognition across diverse handwriting styles.
- Experiment with additional CNN architectures.
- Optimize model inference and reduce cold-start delays.
- Improve mobile responsiveness.
- Extend recognition to multiple handwritten digits.

---

## Project Information

- **Project:** DigitLab AI
- **Domain:** Machine Learning / Deep Learning
- **Category:** Computer Vision
- **Model:** Convolutional Neural Network
- **Version:** 1.0
- **Developer:** Mohana Priya D

---

### DigitLab AI

*Your Handwriting. Decoded by AI.*
