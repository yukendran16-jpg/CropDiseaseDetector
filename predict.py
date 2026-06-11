from flask import Flask, request
import tensorflow as tf
import numpy as np
import os
from PIL import Image

app = Flask(__name__)

# =========================
# Load Model
# =========================
model = tf.keras.models.load_model("model.h5", compile=False)

# =========================
# IMPORTANT: Class names
# 👉 must match dataset folder order
# =========================
class_names = [
    "Class 1",
    "Class 2",
    "Class 3"
]

IMG_SIZE = (128, 128)

# =========================
# Image Preprocess (MATCH TRAINING)
# =========================
def prepare_image(img_path):
    img = Image.open(img_path).convert("RGB")
    img = img.resize(IMG_SIZE)

    img_array = np.array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    return img_array

# =========================
# HOME PAGE (Browser UI)
# =========================
@app.route("/")
def home():
    return """
    <h1>🌿 Crop Disease Detection</h1>

    <form action="/predict" method="post" enctype="multipart/form-data">
        <input type="file" name="file" required>
        <br><br>
        <input type="submit" value="Predict">
    </form>
    """

# =========================
# PREDICT ROUTE
# =========================
@app.route("/predict", methods=["POST"])
def predict():

    if "file" not in request.files:
        return "No file uploaded"

    file = request.files["file"]

    os.makedirs("uploads", exist_ok=True)

    path = os.path.join("uploads", file.filename)
    file.save(path)

    # preprocess
    img = prepare_image(path)

    # prediction
    prediction = model.predict(img)

    index = np.argmax(prediction)
    confidence = float(prediction[0][index]) * 100

    return f"""
    <h2>🌿 Prediction Result</h2>
    <h3>Disease: {class_names[index]}</h3>
    <h3>Confidence: {round(confidence, 2)}%</h3>

    <br>
    <a href="/">Try Again</a>
    """

# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)