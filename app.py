from fastapi import FastAPI, UploadFile, File
from PIL import Image
import tensorflow as tf
import numpy as np
import io

app = FastAPI(
    title="Algae Classification API",
    version="1.0"
)

CLASSES = [
    'Anabaena',
    'Aphanizomenon',
    'Gymnodinium',
    'Karenia',
    'Microcystis',
    'Noctiluca',
    'Nodularia',
    'Nostoc',
    'Oscillatoria',
    'Prorocentrum',
    'Skeletonema',
    'nontoxic',
    'not_algae'
]

MODEL_PATH = "best_resnet101v2_fp16.tflite"

interpreter = tf.lite.Interpreter(
    model_path=MODEL_PATH
)

interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()


@app.get("/")
def home():
    return {
        "message": "Algae Classification API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/predict")
async def predict(
    image: UploadFile = File(...)
):

    contents = await image.read()

    img = Image.open(
        io.BytesIO(contents)
    ).convert("RGB")

    img = img.resize((224, 224))

    img = np.array(img).astype(np.float32)

    img = tf.keras.applications.resnet_v2.preprocess_input(
        img
    )

    img = np.expand_dims(img, axis=0)

    img = img.astype(
        input_details[0]["dtype"]
    )

    interpreter.set_tensor(
        input_details[0]["index"],
        img
    )

    interpreter.invoke()

    predictions = interpreter.get_tensor(
        output_details[0]["index"]
    )[0]

    best_idx = int(
        np.argmax(predictions)
    )

    confidence = float(
        predictions[best_idx] * 100
    )

    top5_idx = np.argsort(
        predictions
    )[::-1][:5]

    top5 = []

    for idx in top5_idx:
        top5.append({
            "class": CLASSES[int(idx)],
            "confidence": round(
                float(predictions[idx] * 100),
                2
            )
        })

    return {
        "predicted_class": CLASSES[best_idx],
        "confidence": round(
            confidence,
            2
        ),
        "top5": top5
    }