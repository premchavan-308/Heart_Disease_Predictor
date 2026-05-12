# 💖 HeartCare AI: Cardiac Risk Predictor

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

An advanced Machine Learning web application designed to predict the likelihood of heart disease based on clinical parameters. Built with **Streamlit** and **K-Nearest Neighbors (KNN)**.

## 🚀 Live Demo
https://xycwjydtnwc3ttmhxcopbe.streamlit.app/

## ✨ Features
- **Modern UI:** Clean, glassmorphism-inspired dashboard.
- **Real-time Analysis:** Instant risk assessment based on user input.
- **Scalable Backend:** Uses Scikit-Learn pipelines for robust data transformation.
- **Responsive Design:** Works on both desktop and mobile browsers.

## 📊 How It Works
The model analyzes 11 clinical features including:
* **Age & Sex**
* **Chest Pain Type** (TA, ATA, NAP, ASY)
* **Resting BP & Cholesterol**
* **Fasting Blood Sugar**
* **Max Heart Rate & ST Slope**



## 🛠️ Installation & Local Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/heart-disease-predictor.git](https://github.com/YOUR_USERNAME/heart-disease-predictor.git)
   cd heart-disease-predictor

 2. **Install dependencies:**
    Bash
    pip install -r requirements.txt

3. **Run the app:**

    Bash
    streamlit run app.py

## 🧠 Model Information

**Algorithm:** K-Nearest Neighbors (KNN)

**Accuracy:** ~87% (on test data)

**Preprocessing:** Standard Scaling & One-Hot Encoding

Disclaimer: This tool is for educational purposes only. Always consult a medical professional for health-related concerns.
