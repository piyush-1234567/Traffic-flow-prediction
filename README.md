# 🚦 Traffic Flow Prediction Using Machine Learning

<p align="center">
  <b>A Machine Learning-powered web application for predicting traffic volume based on time, day, temperature, and rainfall.</b>
</p>

<p align="center">
  <a href="https://traffic-flow-prediction-piyush.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo"/>
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?style=for-the-badge" alt="Machine Learning"/>
  <img src="https://img.shields.io/badge/Status-Deployed-success?style=for-the-badge" alt="Deployed"/>
</p>

---

## 🌐 Live Application

**Try the project here:**

### 👉 [Traffic Flow Prediction – Live Demo](https://traffic-flow-prediction-piyush.streamlit.app/)

Explore the application, enter traffic-related parameters, and generate traffic volume predictions directly through your browser.

---

## 📌 Project Overview

Traffic congestion is a common problem in urban areas. Predicting traffic volume can help understand traffic patterns and support better transportation planning.

This project uses **Machine Learning** to predict the estimated number of vehicles per hour based on different input parameters.

A Random Forest Regression model is trained on a synthetically generated dataset and integrated into an interactive Streamlit dashboard.

The application allows users to enter environmental and time-related information and receive an estimated traffic volume along with a traffic condition classification.

## ✨ Features

- 🚗 Traffic volume prediction using Machine Learning.
- 🕒 Hour-based traffic prediction.
- 📅 Day-of-week based prediction.
- 🌡️ Temperature-based input.
- 🌧️ Rainfall condition input.
- 📊 Interactive traffic visualization.
- 📈 Historical traffic data analysis.
- 🎯 Low, Moderate, and Heavy traffic classification.
- 🌐 Public deployment using Streamlit Community Cloud.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest Regressor | Prediction model |
| Joblib | Model serialization |
| Streamlit | Web application and UI |
| Matplotlib | Data visualization |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Deployment |

## 🧠 Machine Learning Approach

The project uses **Random Forest Regression** to estimate traffic volume.

### Input Features

| Feature | Description |
|---|---|
| Hour | Hour of the day (0–23) |
| Day | Day of the week (0–6) |
| Temperature | Temperature in Celsius |
| Rain | Rainfall indicator (0 or 1) |

### Target Variable

`traffic_volume`

Represents the estimated number of vehicles per hour.

### Model Training Pipeline

1. Generate a synthetic traffic dataset.
2. Prepare input features and target variable.
3. Split the dataset into training and testing sets.
4. Train a Random Forest Regression model.
5. Evaluate model performance.
6. Save the trained model using Joblib.
7. Integrate the model into the Streamlit application.

### Model Evaluation

The model is evaluated using:

- Mean Absolute Error (MAE)
- R² Score

**Initial training results:**

| Metric | Result |
|---|---:|
| MAE | 92.30 |
| R² Score | 0.854 |

*These results are from the synthetic dataset and do not represent real-world traffic prediction accuracy.*

## 🏗️ Project Architecture

```text
User Input
    |
    v
Streamlit Dashboard
    |
    v
Input Feature Processing
    |
    v
Trained Random Forest Model
    |
    v
Traffic Volume Prediction
    |
    v
Traffic Classification
    |
    v
Visualization & Results
```

## 📂 Project Structure

```text
traffic-flow-prediction/
│
├── app.py
│   └── Streamlit application
│
├── train_model.py
│   └── Dataset generation and model training
│
├── traffic.csv
│   └── Generated synthetic traffic dataset
│
├── model.pkl
│   └── Serialized trained ML model
│
├── requirements.txt
│   └── Project dependencies
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/piyush-1234567/traffic-flow-prediction.git

cd traffic-flow-prediction
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the Machine Learning model

```bash
python train_model.py
```

This generates:

- `traffic.csv`
- `model.pkl`

### 5. Run the application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

## 📊 How to Use

1. Open the web application.
2. Select the hour of the day.
3. Choose the day of the week.
4. Enter the temperature.
5. Select the rainfall condition.
6. Click **Predict Traffic**.
7. View the estimated traffic volume and traffic classification.
8. Explore the historical traffic visualization.

## 🚀 Deployment

The application is deployed using **Streamlit Community Cloud**.

Deployment workflow:

```text
Local Development
       |
       v
     GitHub
       |
       v
Streamlit Community Cloud
       |
       v
   Live Web App
```

Live URL:

https://traffic-flow-prediction-piyush.streamlit.app/

## ⚠️ Dataset Disclaimer

This project currently uses a synthetically generated dataset containing 3,000 records.

The dataset is generated programmatically using NumPy and Pandas to demonstrate the complete Machine Learning workflow.

It does not contain actual traffic sensor readings, GPS measurements, or government traffic records.

Therefore, predictions should be treated as educational demonstrations rather than reliable real-world traffic forecasts.

## 🔮 Future Improvements

- Integrate real-world traffic datasets.
- Support predictions for specific road locations.
- Incorporate historical traffic patterns.
- Experiment with XGBoost and time-series forecasting.
- Integrate real-time traffic APIs.
- Improve prediction accuracy through feature engineering.
- Add geographical traffic visualization.
- Compare multiple Machine Learning algorithms.

## 👨‍💻 Author

**Piyush Jain**

Full Stack Developer | Machine Learning Enthusiast

- GitHub: [@piyush-1234567](https://github.com/piyush-1234567)
- Project Repository: [Traffic Flow Prediction](https://github.com/piyush-1234567/traffic-flow-prediction)
- Live Demo: [Open Application](https://traffic-flow-prediction-piyush.streamlit.app/)

---

<p align="center">
  <b>Built with Python, Machine Learning, and Streamlit ❤️</b>
</p>