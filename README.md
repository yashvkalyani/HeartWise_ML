# ❤️ Heart Disease Prediction Engine

![GitHub release](https://img.shields.io/github/v/release/Yash4305d-y/Heart_Disease_Prediction_Engine)
![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?logo=streamlit)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end Machine Learning project that predicts the likelihood of heart disease using multiple classification algorithms and an interactive Streamlit web application.

> **✅ Project Status:** Completed. Multiple machine learning models were trained, evaluated, and compared to identify the best-performing classifier.

---

# 🌐 Live Demo

Try the deployed application here:

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://heartwise-ml.streamlit.app/)

The deployed web application uses the **K-Nearest Neighbors (KNN)** model, which achieved the highest performance during model evaluation.

---

# ✨ Streamlit App Features

- ❤️ Real-time Heart Disease Risk Prediction
- 📊 Personalized Risk Assessment
- ❤️ **Why HeartWise Thinks So** – Explainable AI-inspired prediction insights
- 🎛️ What-If Health Simulator
- 📄 Downloadable **HeartWise ML Clinical Risk Assessment Report (PDF)**
- 📈 Interactive Plotly visualizations
- 📚 Medical glossary with expandable explanations
- 💡 Normal range guidance for medical inputs
- 📝 Helpful tooltips for medical terminology
- 📱 Clean and responsive Streamlit interface

---

# 📊 Machine Learning Workflow

The project follows a complete machine learning workflow:

1. Data Exploration and Understanding
2. Data Preprocessing
3. Categorical Feature Encoding
4. Feature Scaling
5. Model Training
6. Model Evaluation
7. Model Comparison
8. Streamlit Deployment

---

# ⚙️ Data Preprocessing

The dataset was prepared before model training using standard preprocessing techniques.

### Data Preparation

- Checked dataset quality
- Prepared categorical and numerical features
- Split data into training and testing sets

### Categorical Encoding

- Applied **One-Hot Encoding** for categorical variables.

### Feature Scaling

- Standardized numerical features using **StandardScaler** to improve the performance of distance-based machine learning algorithms.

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

Among all evaluated classifiers, **K-Nearest Neighbors (KNN)** achieved the highest overall performance, delivering the best balance between Accuracy and F1-Score.

The trained KNN model powers the deployed Streamlit application.

---

# 🧪 Models Evaluated

- ✅ Logistic Regression
- ✅ K-Nearest Neighbors (KNN)
- ✅ Support Vector Machine (SVM)
- ✅ Naive Bayes
- ✅ Decision Tree

---

# 🛠️ Tech Stack

### Programming Language

- Python

### Data Analysis

- NumPy
- Pandas

### Machine Learning

- Scikit-learn

### Data Visualization

- Matplotlib
- Seaborn
- Plotly

### Web Application

- Streamlit

### Report Generation

- FPDF2

---

# 🚀 Project Workflow

```text
Heart Disease Dataset
          │
          ▼
Data Exploration
          │
          ▼
Data Preprocessing
          │
          ▼
Encoding & Feature Scaling
          │
          ▼
Train Multiple ML Models
          │
          ▼
Performance Evaluation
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
- Cross-validation for more robust evaluation
- Additional classification algorithms
- Ensemble learning (Random Forest, XGBoost)
- Prediction history
- User authentication
- Enhanced dashboard and analytics

---

# 📌 Conclusion

This project demonstrates a complete end-to-end Machine Learning workflow for heart disease prediction, covering data preprocessing, model training, evaluation, comparison, and deployment.

Five machine learning classifiers were trained and evaluated, with **K-Nearest Neighbors (KNN)** emerging as the best-performing model, achieving an **Accuracy of 89.67%** and an **F1-Score of 0.9073**.

The trained model has been deployed as **HeartWise ML**, an interactive Streamlit application that enables users to:

- Predict heart disease risk in real time
- Understand the factors influencing the prediction
- Explore how changing health parameters affects predictions using the What-If Health Simulator
- Download a personalized Clinical Risk Assessment Report
- Learn medical terminology through built-in guidance and tooltips

This project combines machine learning with an intuitive user interface to make predictive healthcare more understandable and accessible.

---

## ⭐ If you found this project useful, consider giving it a star!
