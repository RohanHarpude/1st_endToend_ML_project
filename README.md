Student Performance Prediction | End-to-End Machine Learning Project

"Python" (https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
"Flask" (https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
"Scikit-learn" (https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
"Pandas" (https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
"NumPy" (https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

Project Overview

An end-to-end machine learning project designed to predict a student's mathematics score based on academic performance and demographic factors.

The project demonstrates the complete machine learning lifecycle, from data analysis and preprocessing to model training, evaluation and integration with a Flask-based web application.

The primary objective is to understand how machine learning models can be integrated into real-world applications using a modular and maintainable project architecture.

Features

- Exploratory Data Analysis (EDA)
- Data ingestion and preprocessing
- Handling numerical and categorical features
- Machine learning regression models
- Model training and evaluation
- Model serialization and reuse
- Automated prediction pipeline
- Modular project architecture
- Custom exception handling
- Interactive Flask-based web application
- AWS Elastic Beanstalk deployment configuration

Problem Statement

Student academic performance can be influenced by various academic, social and demographic factors.

This project aims to develop a machine learning system that estimates a student's mathematics score using relevant input features.

Input Features

Feature| Description
Gender| Gender of the student
Race/Ethnicity| Demographic group
Parental Education| Education level of the student's parents
Lunch| Type of lunch provided
Test Preparation Course| Completion status of the preparation course
Reading Score| Marks obtained in reading
Writing Score| Marks obtained in writing

Target Variable: Mathematics Score

Technology Stack

Technology| Purpose
Python| Core programming language
Pandas| Data manipulation and analysis
NumPy| Numerical computations
Seaborn| Data visualization
Scikit-learn| Preprocessing and machine learning
CatBoost| Gradient boosting
XGBoost| Gradient boosting
Flask| Web application development
HTML| User interface
Dill| Model serialization
AWS Elastic Beanstalk| Deployment configuration
Git & GitHub| Version control

Machine Learning Workflow

Dataset
   |
   v
Exploratory Data Analysis
   |
   v
Data Ingestion
   |
   v
Data Preprocessing
   |
   v
Model Training and Evaluation
   |
   v
Model Serialization
   |
   v
Prediction Pipeline
   |
   v
Flask Web Application
   |
   v
Student Mathematics Score

Project Structure

1st_endToend_ML_project/
|
|-- artifacts/
|   |-- model.pkl
|   |-- preprocessor.pkl
|
|-- catboost_info/
|-- ebextensions/
|-- notebook/
|-- proj/
|
|-- src/
|   |-- pipeline/
|   |   |-- predict_pipeline.py
|   |-- exception.py
|   |-- utils.py
|
|-- templates/
|   |-- index.html
|   |-- home.html
|
|-- app.py
|-- application.py
|-- requirements.txt
|-- setup.py
|-- .gitignore
|-- README.md

Installation and Setup

1. Clone the repository

git clone https://github.com/RohanHarpude/1st_endToend_ML_project.git

2. Navigate to the project directory

cd 1st_endToend_ML_project

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

5. Install the required dependencies

pip install -r requirements.txt
pip install flask scikit-learn

6. Run the Flask application

python app.py

7. Open the application

Visit the following URL in your browser:

http://127.0.0.1:5000

How It Works

1. The user enters student information through the web interface.
2. Flask receives the input data.
3. The input is converted into a Pandas DataFrame.
4. The saved preprocessing object transforms the input features.
5. The trained machine learning model generates a prediction.
6. The predicted mathematics score is displayed on the web application.

Key Learning Outcomes

Through this project, I gained practical experience in:

- Building end-to-end machine learning applications.
- Performing exploratory data analysis.
- Implementing data preprocessing pipelines.
- Training and evaluating regression models.
- Understanding ensemble learning and boosting algorithms.
- Saving and loading trained machine learning models.
- Integrating machine learning models with Flask.
- Implementing modular and reusable Python code.
- Understanding cloud deployment configurations.
- Managing source code using Git and GitHub.

Future Improvements

- Improve the user interface and responsiveness.
- Add interactive data visualization dashboards.
- Implement automated model retraining.
- Integrate Docker for containerization.
- Implement CI/CD using GitHub Actions.
- Introduce model performance monitoring.
- Add REST API endpoints.
- Implement automated testing.
- Evaluate model fairness across demographic groups.

Disclaimer

This project is developed for educational and demonstration purposes. Predictions are statistical estimates and should not be used as the sole basis for evaluating students or making academic decisions.

Author

Rohan Harpude

B.Tech Computer Science Student

Interested in Machine Learning, Software Development and Cloud Computing.

GitHub: "RohanHarpude" (https://github.com/RohanHarpude)

Support

If you find this project useful, consider giving the repository a star.

---

Built as a hands-on project to explore the complete lifecycle of a machine learning application.
