# AutoSense AI – Intelligent Vehicle Fault Detection System

## Project Overview

AutoSense AI is a machine learning-based vehicle engine condition prediction and sensor fault analysis system. It analyses engine sensor readings to identify unusual operating conditions and provide possible fault locations and suggested inspections.

## Features

- Engine condition prediction using machine learning
- Decision Tree and Random Forest classification
- Hyperparameter optimization using GridSearchCV
- Sensor-based potential fault detection
- Identification of potentially affected engine systems
- Interactive web interface
- SQLite prediction history
- Downloadable PDF analysis reports
- Data visualization and model performance analysis

## Technologies Used

- Python
- Flask
- HTML, CSS and JavaScript
- SQLite
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- Joblib
- ReportLab

## Input Parameters

- Engine RPM
- Lubricating oil pressure
- Fuel pressure
- Coolant pressure
- Lubricating oil temperature
- Coolant temperature

## System Architecture

Sensor Input → Data Validation → ML Prediction → Sensor Fault Analysis → SQLite Database → Result Display → PDF Report

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AutoSense-AI.git
cd AutoSense-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open the application at:

http://127.0.0.1:5000

## Applications

- Vehicle condition monitoring research
- Predictive maintenance prototypes
- Automotive sensor data analysis
- Machine learning-based fault detection
- Educational automotive diagnostic systems

## Limitations

This project uses historical sensor data and statistical reference ranges. Potential fault alerts are not confirmed mechanical diagnoses. The meanings of the dataset's Class 0 and Class 1 labels require verification from the original dataset documentation.

This system is an educational prototype and is not intended to replace professional vehicle diagnostic equipment.

## Future Enhancements

- Real-time vehicle sensor integration
- OBD-II communication
- Improved machine learning accuracy
- IoT-based remote vehicle monitoring
- Real-time predictive maintenance

## Author

**sathana2410831-source**

## Project Screenshots

### 1. AutoSense AI Dashboard

![Dashboard](screenshots/dashboard.png)

### 2. Engine Fault Detection

![Fault Detection](screenshots/prediction.png)

### 3. Prediction History

![Prediction History](screenshots/history.png)

### 4. Downloadable PDF Report

![PDF Report](screenshots/report.png)
