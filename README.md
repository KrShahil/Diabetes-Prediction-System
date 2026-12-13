# 🩺 Diabetes Prediction System

A Machine Learning-based web application that predicts the likelihood of diabetes based on patient health parameters. Built using Python, Scikit-learn, NumPy and Streamlit.

## 📌 Overview

The Diabetes Prediction System is designed to analyze patient health information and estimate the likelihood of diabetes using a trained Machine Learning model.

The application provides a simple and interactive interface where users can enter health-related information and receive an instant prediction.

## 🎯 Problem Statement

Diabetes is a common health condition that requires early awareness and monitoring. This project demonstrates how Machine Learning can be used to analyze health parameters and estimate diabetes risk.

## ✨ Features

- Interactive and user-friendly web interface.
- Patient health information input.
- Machine Learning-based prediction.
- Feature scaling before prediction.
- Instant prediction results.
- Separate high-risk and low-risk result messages.

## 🖥️ Application Preview

<!-- Add your application screenshot here -->

![Application Screenshot](screenshots/homepage.png)

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Frontend / UI:** Streamlit
- **Machine Learning:** Scikit-learn
- **Numerical Computing:** NumPy
- **Data Processing:** Pandas
- **Development Environment:** Jupyter Notebook, VS Code

## 📊 Input Parameters

The application accepts eight input parameters:

1. Pregnancies
2. Glucose Level
3. Blood Pressure
4. Skin Thickness
5. Insulin Level
6. Body Mass Index (BMI)
7. Diabetes Pedigree Function
8. Age

## ⚙️ Machine Learning Workflow

1. Dataset loading.
2. Data preprocessing.
3. Feature scaling.
4. Model training.
5. Model serialization.
6. Loading the trained model.
7. Predicting results based on user input.

## 📂 Project Structure

```text
Diabetes-Prediction-System/
│
├── app.py
├── diabetes.csv
├── model.pkl
├── scaling.pkl
├── requirements.txt
├── modelcheck.ipynb
├── pimaindian.ipynb
├── README.md
└── .gitignore
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/KrShahil/Diabetes-Prediction-System.git
```

### 2. Navigate to the project directory

```bash
cd Diabetes-Prediction-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

Open your browser at:

http://localhost:8501

## 🔮 Future Improvements

- Improve prediction performance through model evaluation and comparison.
- Add interactive data visualizations.
- Improve the user interface and experience.
- Add prediction history.
- Implement user authentication.

## ⚠️ Disclaimer

This project is developed for educational purposes only. The predictions are not a substitute for professional medical diagnosis or advice.

## 👨‍💻 Author

**Kumar Shahil**

B.Tech – Computer Science and Engineering

Haldia Institute of Technology

- GitHub: https://github.com/KrShahil

---

⭐ If you find this project interesting, consider giving the repository a star!
