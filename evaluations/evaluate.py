
from pathlib import Path
import csv

import numpy as np
import matplotlib.pyplot as plt

from PIL import Image
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from src.prediction import predict_digit


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "evaluations" / "dataset"
RESULTS_DIR = BASE_DIR / "evaluations" / "results"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Supported image formats
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}

actual_labels = []
predicted_labels = []
records = []

print("\nDIGITLAB AI - MODEL EVALUATION")
print("=" * 40)

# Read images from folders 0 to 9
for digit in range(10):

    digit_folder = DATASET_DIR / str(digit)

    if not digit_folder.exists():
        print(f"Missing folder: {digit}")
        continue

    images = [
        path for path in digit_folder.iterdir()
        if path.suffix.lower() in IMAGE_EXTENSIONS
    ]

    print(f"\nTesting digit {digit}: {len(images)} images")

    for image_path in images:

        try:
            with Image.open(image_path) as image:
                image = image.convert("RGB")

                predicted, confidence, probabilities, processed_image = (
                    predict_digit(image)
                    ) 

            actual_labels.append(digit)
            predicted_labels.append(predicted)

            records.append({
                "filename": image_path.name,
                "actual_digit": digit,
                "predicted_digit": predicted,
                "confidence": confidence,
                "correct": predicted == digit
            })

            status = "CORRECT" if predicted == digit else "WRONG"

            print(
                f"{image_path.name}: "
                f"Predicted {predicted} | "
                f"Confidence {confidence:.2%} | {status}"
            )

        except Exception as error:
            print(f"Could not process {image_path.name}: {error}")


# Stop if no images were evaluated
if not actual_labels:
    raise RuntimeError("No valid images found in the dataset.")

# Calculate overall accuracy
accuracy = accuracy_score(
    actual_labels,
    predicted_labels
)

# Generate classification report
report = classification_report(
    actual_labels,
    predicted_labels,
    labels=list(range(10)),
    zero_division=0
)

# Generate confusion matrix
matrix = confusion_matrix(
    actual_labels,
    predicted_labels,
    labels=list(range(10))
)

# Calculate average confidence
average_confidence = np.mean([
    record["confidence"] for record in records
])

# Display results
print("\n" + "=" * 40)
print("EVALUATION SUMMARY")
print("=" * 40)

print(f"Total images: {len(actual_labels)}")
print(f"Correct predictions: {sum(a == p for a, p in zip(actual_labels, predicted_labels))}")
print(f"Incorrect predictions: {sum(a != p for a, p in zip(actual_labels, predicted_labels))}")
print(f"Accuracy: {accuracy:.2%}")
print(f"Average confidence: {average_confidence:.2%}")

print("\nCLASSIFICATION REPORT")
print(report)

# Save individual predictions
csv_path = RESULTS_DIR / "predictions.csv"

with open(csv_path, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=records[0].keys()
    )
    writer.writeheader()
    writer.writerows(records)

# Save classification report
report_path = RESULTS_DIR / "classification_report.txt"

with open(report_path, "w") as file:
    file.write("DIGITLAB AI EVALUATION\n\n")
    file.write(f"Total images: {len(actual_labels)}\n")
    file.write(f"Accuracy: {accuracy:.2%}\n")
    file.write(f"Average confidence: {average_confidence:.2%}\n\n")
    file.write(report)

# Plot confusion matrix
plt.figure(figsize=(9, 7))

plt.imshow(matrix, interpolation="nearest")
plt.title("DigitLab AI - Confusion Matrix")
plt.xlabel("Predicted Digit")
plt.ylabel("Actual Digit")

plt.xticks(range(10))
plt.yticks(range(10))

plt.colorbar()

for i in range(10):
    for j in range(10):
        plt.text(j, i, matrix[i, j], ha="center", va="center")

plt.tight_layout()

matrix_path = RESULTS_DIR / "confusion_matrix.png"
plt.savefig(matrix_path, dpi=150)
plt.close()

print("\nResults saved successfully!")
print(f"Predictions: {csv_path}")
print(f"Report: {report_path}")
print(f"Confusion matrix: {matrix_path}")
