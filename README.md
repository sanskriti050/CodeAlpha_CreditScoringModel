# 💳 Credit Scoring Prediction System

A Machine Learning project developed as part of the **CodeAlpha Machine Learning Internship**. This project predicts whether a customer has **Good Credit Risk** or **Bad Credit Risk** based on their financial and personal information using Machine Learning algorithms.

---

## 📌 Project Overview

The Credit Scoring Prediction System helps financial institutions evaluate the creditworthiness of customers by analyzing multiple financial attributes. The project uses the German Credit Dataset and compares different classification algorithms to achieve the best prediction accuracy.

---

## 🚀 Features

- Predicts Good or Bad Credit Risk
- Data Preprocessing & Feature Encoding
- Exploratory Data Analysis (EDA)
- Multiple Machine Learning Models
- Model Comparison
- Feature Importance Visualization
- Trained Model Saved using Joblib
- Interactive Streamlit Web Application
- User-Friendly Interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

---

## 📂 Dataset

**Dataset:** German Credit Dataset

The dataset contains customer financial information such as:

- Status of Existing Account
- Loan Duration
- Credit History
- Purpose
- Credit Amount
- Savings Account
- Employment
- Installment Rate
- Age
- Housing
- Job
- Telephone
- Foreign Worker
- And other financial attributes

Target Variable:

- **Good Credit**
- **Bad Credit**

---

## 🤖 Machine Learning Models Used

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

---

## 📊 Model Evaluation

Evaluation Metrics Used:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- Feature Importance

Random Forest was selected as the final model due to its better overall performance.

---

## 📁 Project Structure

```
CodeAlpha_CreditScoringModel/

│── dataset/
│ └── german_credit_data.csv

│── notebook/
│ └── Credit_Scoring_Model.ipynb

│── credit_scoring_model.pkl

│── label_encoders.pkl

│── app.py

│── requirements.txt

│── README.md
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/CodeAlpha_CreditScoringModel.git
```

Move into the project directory

```bash
cd CodeAlpha_CreditScoringModel
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

## 💻 Application Workflow

1. Enter customer details.
2. Click **Predict Credit Risk**.
3. The model analyzes the information.
4. Displays:

- Good Credit Risk ✅
- Bad Credit Risk ❌

Also shows prediction confidence.

---

## 📸 Output

The application provides:

- Credit Risk Prediction
- Prediction Confidence
- Interactive User Interface

---

## 🎯 Future Improvements

- Deploy on Streamlit Cloud
- Add Credit Score Percentage
- Improve UI Design
- Support CSV Upload
- Explainable AI (SHAP)

---

## 👩‍💻 Developed By

**Sanskriti Agarwal**

B.Tech (Artificial Intelligence & Machine Learning)

GLA University, Mathura

---

## 📜 Internship

This project was developed as **Task 1** for the **CodeAlpha Machine Learning Internship**.

---

## ⭐ If you like this project, don't forget to give it a Star on GitHub!