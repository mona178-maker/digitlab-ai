
from pathlib import Path
import numpy as np
from tensorflow import keras
from .preprocessing import preprocess_image

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "mnist_cnn.keras"

model = keras.models.load_model(MODEL_PATH)

def predict_digit(image):
    image_array, processed_image = preprocess_image(image)

    probabilities = model.predict(image_array, verbose=0)[0]
    predicted_digit = int(np.argmax(probabilities))
    confidence = float(np.max(probabilities))

    return predicted_digit, confidence, probabilities, processed_image
