# Smart Railway Resource Planning System 🚆

## Overview

The **Smart Railway Resource Planning System** is a data-driven application designed to help railway planners optimize railway resources using historical and operational data.

The system analyzes passenger demand patterns and predicts future demand to support smarter decisions about:

* Train and coach allocation
* Platform utilization
* Peak travel demand planning
* Reducing overcrowding

The project demonstrates how **data analytics and machine learning** can support better operational planning in railway systems.

---

## Problem Statement

Railway networks often face challenges such as overcrowded trains, inefficient coach allocation, and poor demand forecasting.

This project addresses these issues by developing a system that:

* Predicts passenger demand for different routes and time periods
* Helps railway planners allocate resources efficiently
* Identifies peak travel periods
* Supports data-driven planning decisions

---

## Key Features

* Passenger demand analysis
* Machine learning based demand prediction
* Resource recommendation system
* Interactive web dashboard
* Synthetic dataset generation
* Visual insights into peak travel demand

---

## Technology Stack

The following technologies were used in this project:

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Plotly
* Faker

---

## Dataset

Real railway operational data is confidential and not publicly available.
Therefore, a **synthetic dataset** was generated for this project.

The dataset was created using Python and the **Faker** library to simulate realistic railway operations.

### Dataset Fields

| Field           | Description              |
| --------------- | ------------------------ |
| Train_ID        | Unique train identifier  |
| Route           | Source–destination route |
| Date            | Travel date              |
| Hour            | Departure hour           |
| Passenger_Count | Number of passengers     |
| Coaches         | Number of coaches        |
| Platform        | Platform number          |
| Weekend         | Weekend indicator        |
| Holiday         | Holiday indicator        |

The synthetic dataset simulates realistic passenger demand patterns for railway planning.

---

## Machine Learning Model

A **Random Forest Regression model** is used to predict passenger demand.

### Input Features

* Route
* Departure hour
* Weekend indicator
* Holiday indicator
* Number of coaches
* Platform number

### Target Variable

* Passenger_Count

The model predicts expected passenger demand for selected travel conditions.

---

## Resource Recommendation Logic

Passenger demand predictions are used to generate operational recommendations.

### Train Capacity

Each coach is assumed to have **72 seats**.

Train Capacity = Number of Coaches × 72

### Occupancy Rate

Occupancy Rate = Predicted Passengers / Train Capacity

### Recommendation Rules

| Occupancy Rate | Recommendation     |
| -------------- | ------------------ |
| < 70%          | No action required |
| 70% – 90%      | Monitor demand     |
| 90% – 110%     | Add extra coach    |
| > 110%         | Run special train  |

These recommendations help railway planners improve passenger experience and reduce overcrowding.

---

## Dashboard

The system includes an interactive **Streamlit dashboard** where users can:

* Visualize passenger demand across time periods
* Explore peak travel hours
* Predict passenger demand for selected routes
* Receive automated resource allocation recommendations

---

## Project Structure
```
Smart-Railway-Resource-Planner
│
├── data
│   └── railway_data.csv
│
├── model
│   └── demand_model.pkl
│
├── generate_data.py
├── train_model.py
├── app.py
│
├── requirements.txt
└── README.md
```
---

## How to Run the Project

### 1. Clone the repository

git clone https://github.com/Chandra-16/Smart-Railway-Resource-Planner.git

cd Smart-Railway-Resource-Planner

### 2. Install dependencies

pip install -r requirements.txt

### 3. Generate synthetic dataset

python generate_data.py

### 4. Train the model

python train_model.py

### 5. Run the dashboard

streamlit run app.py

The application will open in your browser.

---

## Example Use Case

A railway planner selects:

* Route
* Hour of travel
* Weekend or holiday indicator
* Number of coaches
* Platform number

The system will:

1. Predict passenger demand
2. Calculate expected occupancy
3. Recommend additional coaches or special trains if required

---

## Future Improvements

Possible improvements include:

* Integration with real-time ticket booking data
* Advanced time-series forecasting models
* Dynamic platform allocation
* Cloud deployment for real-time railway planning
* Integration with railway scheduling systems

---

## Author

M Prabhath Chandra
B.Tech – Artificial Intelligence & Data Science

---

## License

This project was developed for educational and hackathon purposes.
