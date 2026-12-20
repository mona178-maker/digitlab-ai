from PIL import Image
from tensorflow.keras.datasets import mnist

from src.prediction import predict_digit

# Load an existing MNIST test image
(_, _), (X_test, y_test) = mnist.load_data()

image = Image.fromarray(X_test[0])

digit, confidence, probabilities = predict_digit(image)

print("Actual digit:", y_test[0])
print("Predicted digit:", digit)
print(f"Confidence: {confidence * 100:.2f}%")