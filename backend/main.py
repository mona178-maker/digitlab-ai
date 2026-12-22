
import base64
from io import BytesIO

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError

from src.prediction import predict_digit

app = FastAPI(
    title="DigitLab AI API",
    description="Handwritten Digit Recognition using CNN",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "https://digitlab-ai.netlify.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "DigitLab AI API is running",
        "status": "online"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": "MNIST CNN"
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    if file.content_type not in ["image/png", "image/jpeg"]:
        raise HTTPException(
            status_code=400,
            detail="Only PNG and JPG images are supported."
        )

    try:
        contents = await file.read()

        image = Image.open(
            BytesIO(contents)
        ).convert("RGB")

        digit, confidence, probabilities, processed_image = predict_digit(image)

        # Convert processed image into Base64
        image_buffer = BytesIO()
        processed_image.save(image_buffer, format="PNG")

        processed_image_base64 = base64.b64encode(
            image_buffer.getvalue()
        ).decode("utf-8")

        return {
            "predicted_digit": digit,
            "confidence": confidence,
            "probabilities": [
                float(value) for value in probabilities
            ],
            "processed_image": processed_image_base64
        }

    except UnidentifiedImageError:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
