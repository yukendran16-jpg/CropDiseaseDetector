# 🌱 Crop Disease Detection System

A Deep Learning-based web application that detects crop diseases from leaf images and generates prediction reports.

## 📌 Project Overview

Crop diseases can significantly affect agricultural productivity. This project uses a Convolutional Neural Network (CNN) model to identify diseases in tomato leaves from uploaded images.

The system allows users to:

- Upload a leaf image
- Predict the disease
- View prediction confidence
- Download a PDF report

---

## 🚀 Features

✅ Upload crop leaf images

✅ Detect plant diseases using Deep Learning

✅ Display prediction confidence

✅ User-friendly web interface

✅ Generate downloadable PDF reports

✅ Fast and accurate prediction

---

## 🛠️ Technologies Used

### Frontend
- HTML
- CSS

### Backend
- Flask
- Python

### Deep Learning
- TensorFlow
- Keras

### Other Libraries
- NumPy
- Pillow (PIL)
- ReportLab

---

## 📂 Project Structure

```text
CropDiseaseDetector/
│
├── dataset/
│
├── static/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── uploads/
│
├── train.py
├── predict.py
├── app.py
├── model.h5
├── report.pdf
└── README.md
```

---

## 📊 Dataset

The model is trained on tomato leaf images belonging to the following classes:

- Tomato Healthy
- Tomato Early Blight
- Tomato Late Blight

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/CropDiseaseDetector.git
cd CropDiseaseDetector
```

### Create Virtual Environment

```bash
python -m venv myenv
```

### Activate Environment

Windows:

```bash
myenv\Scripts\activate
```

Linux/Mac:

```bash
source myenv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🧠 Train the Model

```bash
python train.py
```

The trained model will be saved as:

```text
model.h5
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔍 How It Works

1. User uploads a leaf image.
2. Image is preprocessed and resized.
3. CNN model analyzes the image.
4. Disease prediction is generated.
5. Confidence score is displayed.
6. PDF report can be downloaded.

---

## 📸 Screenshots

### Home Page
(Add Screenshot)

### Prediction Result
(Add Screenshot)

### PDF Report
(Add Screenshot)

---

## 🎯 Advantages

- Early disease detection
- Improved crop management
- Easy to use
- Cost-effective solution
- Supports farmers and researchers

---

## 🔮 Future Enhancements

- Support multiple crop types
- Mobile application
- Real-time camera detection
- Treatment recommendations
- Cloud deployment

---

## 📚 Learning Outcomes

- Deep Learning with TensorFlow
- CNN Image Classification
- Flask Web Development
- Model Deployment
- PDF Report Generation

---

## 👨‍💻 Author

**Yukendran M**

Student Project – Crop Disease Detection System

---

## 📄 License

This project is developed for educational and learning purposes.
