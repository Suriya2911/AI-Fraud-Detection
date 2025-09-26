# AI-Powered Fraud Detection System

## Project Overview
A real-time fraud detection system that uses Machine Learning to identify fraudulent credit card transactions. The system analyzes transaction patterns and provides instant fraud predictions through a REST API.

## Features
- Machine Learning Model: Random Forest classifier trained on 284,807 transactions
- Real-time API: FastAPI backend with automatic documentation
- Database Integration: MySQL for storing predictions
- Cloud Integration: Google Colab for ML training + Ubuntu server for deployment

## Tech Stack
- Python, Scikit-learn, Random Forest, SMOTE
- FastAPI, Uvicorn, MySQL
- Google Colab, Ngrok

## Project Structure

AI-Fraud-Detection/
├── notebooks/
│ └── 01_ML_Model_Training.ipynb
├── src/
│ ├── main.py
│ ├── database.py
│ └── requirements.txt
├── docs/
│ ├── api_testing_commands.txt
│ └── colab_connection.py
└── README.md


## Installation
```bash
git clone https://github.com/yourusername/AI-Fraud-Detection.git
cd AI-Fraud-Detection
pip install -r src/requirements.txt

DATA SET:[The dataset is available in Kaggle.

https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

Usage:

1.Train ML model in Google Colab notebook

2.Start FastAPI server: python src/main.py

3.Test API endpoints with provided commands

Model Performance :

*Accuracy: 99.5% on test data

*ROC-AUC Score: 0.98

*Dataset: 284,807 transactions (492 fraudulent)

API Endpoints

*GET / - Health check

*POST /predict - Fraud prediction

*GET /health - System status

Example Response

json
{
  "status": "success",
  "data": [{
    "id": 1,
    "time_val": 100.5,
    "amount": 250.0,
    "prediction": false,
    "probability": 0.15
  }]
}