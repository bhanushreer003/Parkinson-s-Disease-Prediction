# Parkinson's Disease Prediction System

A machine learning-based web application developed using Python, Flask, XGBoost, HTML, and MySQL to predict Parkinson's disease from submitted input features.

## Overview

This project integrates a trained XGBoost classification model with a Flask web application. It provides user registration, login, dataset upload, data preview, prediction, and visualization features.

## Technologies Used

- Python
- Flask
- HTML
- XGBoost
- Pandas
- NumPy
- Matplotlib
- MySQL
- Flask-MySQLdb
- Jupyter Notebook
- Pickle

## Features

- User Registration and Login
- MySQL Database Integration
- CSV Dataset Upload and Preview
- Machine Learning-Based Prediction
- Model Performance Visualization
- Chart Visualization

## Model Information

| Parameter | Details |
|---|---|
| Algorithm | XGBoost Classifier |
| Model File | `model.pkl` |
| Number of Classes | 2 |
| Number of Trees | 100 |
| Reported Accuracy | 94.87% |
| Prediction Output | Normal / Abnormal |

## Project Structure

text
Parkinsons-Disease-Prediction/
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
├── Parkinson's disease.ipynb
├── Parkinsson disease.csv
├── data.csv
├── accuracy.txt
├── test.txt
├── index.html
├── signup.html
├── login.html
├── upload.html
├── preview.html
├── prediction.html
├── performance.html
└── chart.html


## Installation and Setup

### 1. Clone the Repository

bash
git clone https://github.com/bhanushreer003/Parkinson-s-Disease-Prediction.git
cd Parkinson-s-Disease-Prediction


### 2. Create a Virtual Environment

bash
python -m venv venv


Activate the virtual environment on Windows:

bash
venv\Scripts\activate


### 3. Install Dependencies

bash
pip install -r requirements.txt


### 4. Configure MySQL

Create the database:

sql
CREATE DATABASE validate;
USE validate;


Create the user table:

sql
CREATE TABLE signin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL
);


Configure the MySQL host, username, password, and database name in `app.py`.

### 5. Verify the Model

Ensure that `model.pkl` is available in the project root and is compatible with the installed machine learning libraries.

### 6. Run the Application

bash
python app.py


Open the application in your browser:

http://127.0.0.1:5000/

## Application Routes

| Route | Description |
|---|---|
| `/` | Home Page |
| `/home` | Home Page |
| `/sign` | Registration Page |
| `/signup` | User Registration |
| `/login` | Login Page |
| `/login2` | Login Processing |
| `/upload` | Dataset Upload Page |
| `/preview` | Dataset Preview |
| `/prediction` | Prediction Page |
| `/predict` | Generate Prediction |
| `/performance` | Model Performance |
| `/chart` | Chart Visualization |

## Model Performance

The project reports **94.87% accuracy** for the XGBoost classification model. This figure reflects the reported result and has not been independently verified.

## Security

- Hash passwords before storing them.
- Keep database credentials and Flask secret keys private.
- Disable debug mode in production.
- Validate uploaded datasets and prediction inputs.
- Protect restricted routes with authentication checks.

## Disclaimer

This project is intended for educational and research purposes only. Its predictions are not a substitute for professional medical evaluation or diagnosis.