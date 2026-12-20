# DigitLab AI
### Your Handwriting. Decoded by AI.

DigitLab AI is a handwritten digit recognition application powered by a Convolutional Neural Network (CNN). It allows users to draw digits or upload handwritten images and receive predictions with confidence scores and probability visualizations.

The project combines deep learning, image preprocessing, backend API development, and an interactive React frontend.

---

## Features

- **Handwritten Digit Recognition:** Recognizes digits from 0 to 9 using a trained CNN.
- **Interactive Drawing Canvas:** Draw digits directly in the application.
- **Image Upload:** Supports PNG and JPG images.
- **Image Preprocessing:** Converts images to grayscale, corrects background polarity, crops and centers digits, and normalizes pixel values.
- **Prediction Results:** Displays predicted digits and model confidence.
- **Probability Visualization:** Shows prediction probabilities across all ten digit classes.
- **Processed Image Preview:** Displays the normalized 28 × 28 input image.
- **Model Insights:** Visualizes model performance and classification metrics.
- **Evaluation System:** Tests the model against an additional collection of handwritten samples.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python, JavaScript |
| Frontend | React, Vite |
| Backend | FastAPI |
| Deep Learning | TensorFlow, Keras |
| Model Architecture | CNN |
| Image Processing | Pillow, NumPy |
| Machine Learning | Scikit-learn |
| Data Analysis | Pandas |
| Visualization | Matplotlib |
| Dataset | MNIST |
| Development Environment | VS Code |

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
handwritten-digit-recognition/
│
├── .streamlit/
│   └── config.toml
│
├── backend/
│   └── main.py
│
├── evaluations/
│   ├── dataset/
│   │   ├── 0/
│   │   ├── 1/
│   │   ├── 2/
│   │   ├── ...
│   │   └── 9/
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
│   └── package.json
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

---

## Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd handwritten-digit-recognition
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
pip install -r requirements.txt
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
npm install
```

### 6. Start the React Application

```bash
npm run dev
```

Open the application:

```text
http://localhost:5173
```

---

## API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Backend and model health |
| POST | `/predict` | Handwritten digit prediction |

The `/predict` endpoint accepts an uploaded image and returns:

- Predicted digit
- Prediction confidence
- Probability distribution for all ten classes

---

## Image Preprocessing Pipeline

Before prediction, input images undergo the following operations:

1. Convert the image to grayscale.
2. Detect and correct background polarity.
3. Identify the digit using pixel intensity.
4. Remove unnecessary empty margins.
5. Resize while preserving aspect ratio.
6. Center the digit on a 28 × 28 black canvas.
7. Normalize pixel values between 0 and 1.
8. Pass the processed image to the CNN.

---

## Model Evaluation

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

## Future Improvements

- Expand the handwritten evaluation dataset.
- Improve recognition across diverse handwriting styles.
- Experiment with additional CNN architectures.
- Deploy the application online.
- Improve model robustness and prediction reliability.

---

## Project Information

**Project:** DigitLab AI

**Domain:** Machine Learning / Deep Learning

**Category:** Computer Vision

**Model:** Convolutional Neural Network

**Version:** 1.0

---

### DigitLab AI
*Your Handwriting. Decoded by AI.*