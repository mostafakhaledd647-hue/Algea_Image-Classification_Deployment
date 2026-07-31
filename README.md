# 🌿 Algae Classification API

A REST API built with **FastAPI** that classifies algae images using a **TensorFlow Lite (TFLite) ResNet101V2** model.

The API accepts an image, preprocesses it, performs inference using the TFLite model, and returns the predicted algae class with confidence scores and the top 5 predictions.

---

## 🚀 Features

* FastAPI REST API
* TensorFlow Lite inference
* Image preprocessing using Pillow
* Returns:

  * Predicted class
  * Confidence score
  * Top 5 predictions
* Health check endpoint

---

## 📁 Project Structure

```text
.
├── app.py
├── best_resnet101v2_fp16.tflite
├── requirements.txt
└── README.md
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/algae-classification-api.git

cd algae-classification-api
```

### 2. Create a virtual environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the API

```bash
uvicorn app:app --reload
```

The server will start at

```
http://127.0.0.1:8000
```

---

## 📚 API Documentation

Interactive Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# Endpoints

## GET /

Returns a welcome message.

Example response

```json
{
  "message": "Algae Classification API Running"
}
```

---

## GET /health

Checks whether the API is running.

Example response

```json
{
  "status": "healthy"
}
```
<img width="1919" height="1024" alt="Deployed API working correctly" src="https://github.com/user-attachments/assets/f65b4c0d-4192-4168-be35-c698d475fe27" />

---

## POST /predict

<img width="1920" height="1025" alt="Microcystis classification on cloud" src="https://github.com/user-attachments/assets/4f0ab961-d343-442c-b770-46f00f7b3c9f" />

### Request

Form Data

| Field | Type       | Required |
| ----- | ---------- | -------- |
| image | Image File | Yes      |

---

### Example using cURL

```bash
curl -X POST \
  "http://127.0.0.1:8000/predict" \
  -F "image=@sample.jpg"
```
<img width="1910" height="915" alt="Swagger UI for API" src="https://github.com/user-attachments/assets/0e0b06c4-f136-4dde-b50c-8fd31e56af44" />

---

### Example Response

```json
{
  "predicted_class": "Microcystis",
  "confidence": 99.21,
  "top5": [
    {
      "class": "Microcystis",
      "confidence": 99.21
    },
    {
      "class": "Oscillatoria",
      "confidence": 0.48
    },
    {
      "class": "Nostoc",
      "confidence": 0.15
    },
    {
      "class": "Anabaena",
      "confidence": 0.09
    },
    {
      "class": "Skeletonema",
      "confidence": 0.04
    }
  ]
}
```
<img width="1920" height="964" alt="Image upload prediction details" src="https://github.com/user-attachments/assets/de7193b2-8998-4368-9210-1374c3d9911d" />

---

## 🧠 Model

* Architecture: ResNet101V2
* Framework: TensorFlow Lite
* Input Size: **224 × 224**
* Input Channels: RGB
* Preprocessing:

  * Resize to 224×224
  * Convert to RGB
  * `tf.keras.applications.resnet_v2.preprocess_input()`

---

## 📂 Supported Classes

* Anabaena
* Aphanizomenon
* Gymnodinium
* Karenia
* Microcystis
* Noctiluca
* Nodularia
* Nostoc
* Oscillatoria
* Prorocentrum
* Skeletonema
* nontoxic
* not_algae

---

## 🛠 Technologies

* FastAPI
* TensorFlow Lite
* NumPy
* Pillow
* Uvicorn

---

## 📜 License

This project is intended for educational and research purposes.
