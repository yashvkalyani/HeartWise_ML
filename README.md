# ❤️ Heart Disease Prediction Engine

![GitHub release](https://img.shields.io/github/v/release/Yash4305d-y/Heart_Disease_Prediction_Engine)
![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?logo=streamlit)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end Machine Learning project that predicts the likelihood of heart disease using multiple classification algorithms, custom feature engineering, and an interactive Streamlit application.

> **✅ Project Status:** Completed. Multiple machine learning models were trained, evaluated, and compared to identify the best-performing classifier.

---

# 🌐 Live Demo

🚀 Try the deployed application here:

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://heartwise-ml.streamlit.app/)

The deployed web application uses the **K-Nearest Neighbors (KNN)** model, which achieved the highest performance during model evaluation.

---

# ✨ Streamlit App Features

- ❤️ Real-time Heart Disease Risk Prediction
- 📊 Personalized Risk Assessment
- ❤️ **Why HeartWise Thinks So** — Explainable AI (XAI) insights
- 🎛️ What-If Health Simulator
- 📄 Downloadable **HeartWise ML Clinical Risk Assessment Report (PDF)**
- 📈 Interactive Plotly Visualizations
- 📚 Medical Glossary & Health Guidance
- 💡 Normal Range Guidance for Medical Inputs
- 📝 Contextual Tooltips for Medical Terminology
- 📱 Responsive and User-Friendly Interface

---

# 📊 Preprocessing Pipeline

To ensure reliable model performance and prevent data leakage, the dataset follows a structured preprocessing pipeline.

### 1️⃣ Data Preprocessing

- Checked for missing values
- Explored feature distributions
- Prepared the dataset for machine learning

### 2️⃣ Categorical Encoding

- Applied One-Hot Encoding to categorical features.
- Used `drop_first=True` to reduce multicollinearity.

### 3️⃣ Feature Scaling

- Standardized numerical features using **StandardScaler** for distance-based algorithms such as KNN and SVM.

### 4️⃣ Model Training

- Trained and evaluated multiple classification algorithms.
- Compared models using Accuracy and F1-Score.
- Selected the best-performing model for deployment.

---

# 💡 Core Architecture

Instead of relying solely on raw medical attributes, this project improves predictive performance through custom feature engineering and interaction terms.

These engineered features enable the models to capture complex relationships between patient characteristics that may not be apparent from individual variables alone.

---

# 📊 Model Performance Comparison

| Rank | Model | Accuracy | F1-Score |
|:---:|------------------------------|:-------:|:-------:|
| 🥇 | **K-Nearest Neighbors (KNN)** | **89.67%** | **0.9073** |
| 🥈 | Logistic Regression | **87.50%** | **0.8856** |
| 🥉 | Naive Bayes | **87.50%** | **0.8844** |
| 4️⃣ | Support Vector Machine (SVM) | **85.33%** | **0.8670** |
| 5️⃣ | Decision Tree | **75.54%** | **0.7805** |

---

# 🏆 Best Performing Model

| Metric | Model | Score |
|--------|------------------------------|--------:|
| Accuracy | **K-Nearest Neighbors (KNN)** | **89.67%** |
| F1-Score | **K-Nearest Neighbors (KNN)** | **0.9073** |

### Analysis

Among all evaluated classifiers, **K-Nearest Neighbors (KNN)** achieved the best overall performance, providing the highest Accuracy and F1-Score.

The deployed application therefore uses the trained **KNN model** for real-time predictions.

---

# 🧪 Models Evaluated

- ✅ Logistic Regression
- ✅ K-Nearest Neighbors (KNN)
- ✅ Support Vector Machine (SVM)
- ✅ Naive Bayes
- ✅ Decision Tree

---

# 🛠️ Tech Stack

### Programming

- Python

### Machine Learning

- Scikit-learn

### Data Processing

- NumPy
- Pandas

### Visualization

- Matplotlib
- Seaborn
- Plotly

### Web Application

- Streamlit

### Report Generation

- FPDF2

---

# 🚀 Project Workflow

```
Medical Dataset
       │
       ▼
Data Cleaning
       │
       ▼
Feature Engineering
       │
       ▼
Categorical Encoding
       │
       ▼
Feature Scaling
       │
       ▼
Model Training
       │
       ▼
Model Evaluation
       │
       ▼
Best Model (KNN)
       │
       ▼
Streamlit Deployment
```

---

# 🔮 Future Improvements

- Hyperparameter tuning using GridSearchCV and RandomizedSearchCV
- Cross-validation for more robust model evaluation
- Feature selection and dimensionality reduction
- Ensemble learning (Random Forest, XGBoost, LightGBM)
- Prediction history for users
- Authentication and user profiles
- Cloud database integration
- Improved analytics dashboard

---

# 📌 Conclusion

This project demonstrates an end-to-end Machine Learning workflow for heart disease prediction, including:

- Data preprocessing
- Feature engineering
- Model training
- Model evaluation
- Model comparison
- Explainable AI
- Interactive Streamlit deployment

Among five evaluated classifiers, **K-Nearest Neighbors (KNN)** achieved the best performance with an **Accuracy of 89.67%** and an **F1-Score of 0.9073**.

The trained model has been deployed as **HeartWise ML**, an interactive web application that allows users to:

- Predict heart disease risk
- Understand what influenced the prediction
- Experiment with health parameters using the What-If Simulator
- Download a personalized Clinical Risk Assessment Report
- Learn medical terminology through built-in guidance

The project highlights how thoughtful preprocessing, feature engineering, and user-centered application design can improve both predictive performance and usability.

---

## ⭐ If you found this project useful, consider giving it a star!
