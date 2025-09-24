import joblib
from fastapi import FastAPI
from pydantic import BaseModel
import os

from fastapi import FastAPI

# Explicitly enable docs at the default path
app = FastAPI(docs_url="/docs", redoc_url="/redoc")

# Test a simple root path to verify the server is working
@app.get("/")
def read_root():
    return {"message": "Server is running"}

# ...rest of your existing code...

# Define the path to your model files
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, "logreg_model.pkl")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "countvectorizer.pkl")

# Load the trained model and vectorizer
try:
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
except FileNotFoundError:
    raise FileNotFoundError("Model or vectorizer file not found. Please ensure 'logreg_model.pkl' and 'countvectorizer.pkl' are in the same directory.")

# Define the label mapping from numerical IDs back to strings
labels = {0: "negative", 1: "neutral", 2: "positive"}

# Pydantic model for request body validation
class PredictionRequest(BaseModel):
    text: str = "Looking forward to the demo!"

@app.post("/predict")
def predict_label(request: PredictionRequest):
    """
    Predicts the classification label and confidence for a given text.
    """
    # Preprocess the input text using the same vectorizer used in training
    text_vectorized = vectorizer.transform([request.text])
    
    # Get the prediction (label ID) and the confidence scores
    prediction_id = model.predict(text_vectorized)[0]
    confidence_scores = model.predict_proba(text_vectorized)[0]
    
    # Map the predicted ID to its label string
    predicted_label = labels[prediction_id]
    
    # Get the confidence score for the predicted label
    confidence = float(confidence_scores[prediction_id])
    
    # Return the JSON response
    return {
        "label": predicted_label,
        "confidence": confidence
    }

# This block allows you to run the app directly from this file
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)