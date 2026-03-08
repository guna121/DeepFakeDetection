# Deepfake Detection System (Image & Video)

## Overview

This project is a **Deepfake Detection System** built using **Python, Flask, TensorFlow, and OpenCV**.
It allows users to upload **images or videos** and detects whether the media is **REAL or FAKE** using a deep learning model.

The application runs on **localhost** and provides a simple web interface for uploading files and viewing detection results.

---

# Features

* Image Deepfake Detection
* Video Deepfake Detection
* Web Interface using Flask
* Localhost Deployment
* Deep Learning Model (CNN)
* Frame-based Video Analysis

---

# Technologies Used

* Python 3
* Flask
* TensorFlow / Keras
* OpenCV
* NumPy
* HTML / CSS

---

# Project Structure

```
deepfake_detector
│
├── app.py
├── create_model.py
├── requirements.txt
│
├── detector
│   ├── __init__.py
│   ├── image_detection.py
│   └── video_detection.py
│
├── model
│   └── deepfake_model.h5
│
├── templates
│   └── index.html
│
└── uploads
```

---

# Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/deepfake-detector.git
cd deepfake-detector
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

# Create the Model

Run the following command to generate the deep learning model file:

```
python create_model.py
```

This will create:

```
model/deepfake_model.h5
```

---

# Run the Application

Start the Flask server:

```
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

# How It Works

1. User uploads an image or video
2. The system loads the trained deep learning model
3. For images:

   * Image is resized to **224x224**
   * Model predicts **Real or Fake**
4. For videos:

   * Frames are extracted
   * Each frame is analyzed by the model
   * Final decision is based on majority prediction

---

# Example Output

```
REAL IMAGE
FAKE IMAGE
VIDEO IS REAL
VIDEO IS FAKE
```

---

# Limitations

* Current model is a **basic CNN** and not trained on large datasets.
* Accuracy can be improved using real deepfake datasets.

Recommended datasets:

* FaceForensics++
* DeepFake Detection Challenge (DFDC)
* Celeb-DF

---

# Future Improvements

* Face detection before analysis
* XceptionNet deepfake model
* Higher accuracy models
* Real-time webcam detection
* Improved user interface
* REST API support

---

# Author

Deepfake Detection System
Built with Python and TensorFlow.

---

# License

This project is for **educational and research purposes**.
