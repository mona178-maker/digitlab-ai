from pathlib import Path
from PIL import Image
from tensorflow.keras.datasets import mnist

(_, _), (X_test, y_test) = mnist.load_data()

sample_path = Path("sample_digit.png")

Image.fromarray(X_test[0]).save(sample_path)

print("Sample saved:", sample_path.resolve())
print("Actual digit:", y_test[0])