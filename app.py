from flask import Flask, request, render_template
import tensorflow as tf
import numpy as np
import os
from PIL import Image
from flask import send_file
from reportlab.pdfgen import canvas

app = Flask(__name__)

# =========================
# Load Model
# =========================
model = tf.keras.models.load_model("model.h5", compile=False)

# =========================
# Class names (update your dataset order)
# =========================
class_names = [
    "Tomato Early Blight",
    "Tomato Late Blight",
    "Tomato Healthy"
]

IMG_SIZE = (128, 128)

# =========================
# Image preprocessing
# =========================
def prepare_image(img_path):
    img = Image.open(img_path).convert("RGB")
    img = img.resize(IMG_SIZE)

    img_array = np.array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    return img_array

# =========================
# HOME PAGE (UI)
# =========================
@app.route("/")
def home():
    return render_template("index.html")

# =========================
# PREDICT ROUTE
# =========================
@app.route("/predict", methods=["POST"])
def predict():

    if "file" not in request.files:
        return "No file uploaded"

    file = request.files["file"]

    upload_folder = os.path.join("static", "uploads")
    os.makedirs(upload_folder, exist_ok=True)

    path = os.path.join(upload_folder, file.filename)
    file.save(path)

    img = prepare_image(path)

    prediction = model.predict(img)

    index = np.argmax(prediction)

    disease = class_names[index]

    confidence = round(float(prediction[0][index]) * 100, 2)

    treatments = {

        "Tomato Early Blight": [
            "Remove infected leaves",
            "Use recommended fungicide",
            "Avoid overhead watering"
        ],

        "Tomato Late Blight": [
            "Improve air circulation",
            "Remove infected plants",
            "Apply fungicide"
        ],

        "Tomato Healthy": [
            "Plant is healthy",
            "Continue regular monitoring"
        ]
    }
    disease_info = {

    "Tomato Early Blight": {
        "description": "A fungal disease causing brown spots on leaves.",
        "symptoms": "Brown circular spots, yellow leaves, leaf drop."
    },

    "Tomato Late Blight": {
        "description": "A serious disease causing dark lesions on leaves.",
        "symptoms": "Dark spots, stem damage, fruit rot."
    },

    "Tomato Healthy": {
        "description": "The plant is healthy.",
        "symptoms": "No disease symptoms detected."
    }
}

    suggestions = treatments.get(
        disease,
        ["No treatment information available"]
    )
    info = disease_info.get(disease)

    return render_template(
    "result.html",
    disease=disease,
    confidence=confidence,
    suggestions=suggestions,
    image_path="/" + path,
    info=info
)
@app.route("/download-report")
def download_report():

    pdf_file = "report.pdf"

    c = canvas.Canvas(pdf_file)

    c.drawString(100, 800, "Crop Disease Detection Report")

    c.drawString(100, 760, "Generated Successfully")

    c.save()

    return send_file(pdf_file, as_attachment=True)

# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)