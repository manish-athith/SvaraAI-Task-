# SvaraAI Reply Classification API

A simple REST API for classifying email replies into "positive," "negative," or "neutral" categories.

## Model

This API uses a **Logistic Regression** model with a **CountVectorizer** for text classification.

## Setup

1.  Clone this repository or ensure you have the project files locally.
2.  Make sure you have `logreg_model.pkl` and `countvectorizer.pkl` in the same directory.
3.  Install the required Python packages:

    ```bash
    pip install -r requirements.txt
    ```

## Running the API

1.  Start the API server from your terminal:

    ```bash
    uvicorn app:app --reload
    ```

    The API will be running at `http://127.0.0.1:8000`.

2.  To view the interactive API documentation and test the endpoint, open your web browser and navigate to:

    `http://127.0.0.1:8000/docs`

## API Endpoint

### `/predict` (POST)

* **Description**: Classifies an email reply.
* **Request Body (JSON)**:
    ```json
    {
        "text": "Looking forward to the demo!"
    }
    ```
* **Response Body (JSON)**:
    ```json
    {
        "label": "positive",
        "confidence": 0.95
    }
    ```