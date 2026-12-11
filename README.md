# 🍷 Wine Quality Prediction Using KNN Classification

## 📌 Project Overview

The Wine Quality Prediction project is a Machine Learning-based application that predicts the quality of wine based on its physicochemical properties.

This project uses the **K-Nearest Neighbors (KNN) Classification algorithm** to classify wine quality based on 11 input features.

A Flask web application is developed to allow users to enter wine characteristics and obtain predicted wine quality.

## 🎯 Objectives

- Predict wine quality using Machine Learning.
- Understand and implement KNN Classification.
- Perform data preprocessing and model evaluation.
- Save and load trained models using Pickle.
- Develop a user-friendly web application using Flask.
- Deploy the application using Gunicorn.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Manipulation |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Seaborn | Exploratory Data Analysis |
| Scikit-learn | Machine Learning |
| KNN | Classification Algorithm |
| Pickle | Model Serialization |
| Flask | Web Application |
| Gunicorn | Production Deployment |
| HTML & CSS | Frontend Development |

## 📂 Dataset Description

**Dataset:** WineQT.csv

The dataset contains physicochemical properties of wine and its corresponding quality score.

### Independent Variables (X)

1. Fixed Acidity
2. Volatile Acidity
3. Citric Acid
4. Residual Sugar
5. Chlorides
6. Free Sulfur Dioxide
7. Total Sulfur Dioxide
8. Density
9. pH
10. Sulphates
11. Alcohol

### Dependent Variable (Y)

- Quality

The target variable represents the wine quality classification.

## ⚙️ Machine Learning Workflow

1. Load the WineQT dataset using Pandas.
2. Remove the unnecessary ID column.
3. Separate independent and dependent variables.
4. Split the dataset into training and testing sets.
5. Build the KNN Classification model.
6. Train the model using training data.
7. Evaluate the model using:
   - Confusion Matrix
   - Accuracy Score
   - Classification Report
8. Save the trained model using Pickle.
9. Load the saved model into the Flask application.
10. Accept user inputs and predict wine quality.

## 🧠 Algorithm Used

### K-Nearest Neighbors (KNN)

KNN is a supervised Machine Learning algorithm used for classification and regression.

In this project, KNN Classification is used to predict wine quality by identifying the nearest data points based on their feature values.

**Model Parameters:**
- Algorithm: KNN Classification
- Number of Neighbors (K): 5
- Train-Test Split: 80:20
- Random State: 42

## 📁 Project Structure

```text
Wine-Quality-Prediction/
│
├── WineQT.csv
├── main.py
├── app.py
├── ML.pkl
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd Wine-Quality-Prediction
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Train the Machine Learning Model

```bash
python main.py
```

This trains the KNN model, evaluates its performance and saves the trained model as `ML.pkl`.

### Step 5: Run the Flask Application

```bash
python app.py
```

### Step 6: Open the Application

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

Enter the wine characteristics and click the **Predict Wine Quality** button to get the prediction.

## 📊 Model Evaluation

The model performance is evaluated using:

- Accuracy Score
- Confusion Matrix
- Precision
- Recall
- F1-Score

These metrics help assess the classification performance of the KNN model.

## 🚀 Deployment

The Flask application can be deployed using a production WSGI server such as Gunicorn.

Example command:

```bash
gunicorn app:app
```

Gunicorn is primarily used in Linux-based deployment environments.

## 🔮 Future Enhancements

- Implement feature scaling using StandardScaler.
- Optimize the K value using hyperparameter tuning.
- Improve classification performance.
- Add interactive data visualizations.
- Deploy the application on a cloud hosting platform.

### ⭐ Conclusion

This project demonstrates the implementation of KNN Classification for predicting wine quality using physicochemical characteristics. It also integrates Machine Learning with Flask to create a simple web-based prediction application.
