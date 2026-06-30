# 🏠 Bangalore House Price Predictor

An AI-powered web application that predicts house prices in Bangalore using Machine Learning.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-2.x-green)
![Scikit-Learn](https://img.shields.io/badge/ScikitLearn-ML-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 🎯 Overview

This project predicts house prices in Bangalore based on:
- Location (50+ areas)
- Total area in sqft
- Number of BHK
- Number of Bathrooms

---

## 🖥️ Demo

| Input | Output |
|--|--|
| Whitefield, 1500 sqft, 3BHK, 2 Bath | ₹ 95.20 Lakhs |
| HSR Layout, 2000 sqft, 4BHK, 3 Bath | ₹ 187.50 Lakhs |
| Electronic City, 1000 sqft, 2BHK, 2 Bath | ₹ 52.30 Lakhs |

---

## 🧠 ML Pipeline
Raw Data → Cleaning → One-Hot Encoding → Train/Test Split
→ Linear Regression → Random Forest → Best Model → Pickle
→ Flask API → HTML/CSS/JS Frontend

## 📊 Model Performance

| Model | RMSE | R² Score |
|--|--|--|
| Linear Regression | 64.57 Lakhs | 0.6650 |
| Random Forest | 65.34 Lakhs | 0.6523 |

---

## 🗂️ Project Structure
house-price-prediction/
│
├── dataset/
│   └── housing.csv          # Bangalore housing data
│
├── static/
│   ├── style.css            # Custom CSS
│   └── script.js            # Frontend logic
│
├── templates/
│   └── index.html           # Main UI
│
├── model.py                 # ML training pipeline
├── app.py                   # Flask backend
├── columns.pkl              # Feature columns
└── README.md

---

## ⚙️ Tech Stack

| Layer | Technology |
|--|--|
| Language | Python 3.11 |
| ML Library | Scikit-Learn |
| Backend | Flask |
| Frontend | HTML + CSS + JavaScript |
| Data | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |

---

## 🚀 How to Run

**1. Clone the repo**
```bash
git clone https://github.com/shadow-tech580/house-price-pridiction.git
cd house-price-pridiction
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn scikit-learn flask
```

**3. Train the model**
```bash
python model.py
```

**4. Run the app**
```bash
python app.py
```

**5. Open browser**
http://127.0.0.1:5000

---

## 📚 Dataset

- **Source:** Kaggle — Bengaluru House Price Data
- **Size:** 13,000+ real property listings
- **Features:** Location, Size, BHK, Bathrooms, Price

---

## 👤 Author

**Harshit **
- GitHub: [@shadow-tech580](https://github.com/shadow-tech580)
- Institute: CGC College of Engineering, Landran
- Program: B.Tech ENC | AI/ML Summer Training 2026

---

## 📌 Part of AI/ML Portfolio

This is **Project 1** of my AI/ML learning journey.
Upcoming projects:
- Sentiment Analysis
- Gender Classification
- Fashion Recommendation
- Face Landmark Detection
