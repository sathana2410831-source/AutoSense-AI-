
from database import (
    init_db,
    save_prediction,
    get_predictions,
    get_prediction_by_id
)

from flask import Flask, render_template, request, send_file, abort
from ml.fault_detection import detect_faults
from report_generator import generate_report

import joblib
import pandas as pd
import math

app = Flask(__name__)

# Initialise database
init_db()

# Load trained model
model = joblib.load("models/best_model.pkl")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:
        rpm = float(request.form["rpm"])
        oil_pressure = float(request.form["oil_pressure"])
        fuel_pressure = float(request.form["fuel_pressure"])
        coolant_pressure = float(request.form["coolant_pressure"])
        oil_temp = float(request.form["oil_temp"])
        coolant_temp = float(request.form["coolant_temp"])

        values = [
            rpm,
            oil_pressure,
            fuel_pressure,
            coolant_pressure,
            oil_temp,
            coolant_temp
        ]

        # Validate input
        if not all(math.isfinite(v) for v in values):
            raise ValueError("Invalid sensor values")

        # Convert sensor values into DataFrame
        data = pd.DataFrame([values], columns=[
            "Engine rpm",
            "Lub oil pressure",
            "Fuel pressure",
            "Coolant pressure",
            "lub oil temp",
            "Coolant temp"
        ])

        # Machine learning prediction
        prediction = int(model.predict(data)[0])

        # Sensor-based fault analysis
        faults = detect_faults(values)

        # Save prediction and fault details
        save_prediction(values, prediction, faults)

        # Generate result
        if faults:
            result = "Potential Engine Issues Detected"
        else:
            result = "No Unusual Sensor Readings Detected"

        return render_template(
            "index.html",
            result=result,
            faults=faults,
            prediction=prediction
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            result="Please enter valid sensor values."
        )


# Prediction history
@app.route("/history")
def history():

    records = get_predictions()

    return render_template(
        "history.html",
        records=records
    )


# Download PDF report
@app.route("/download_report/<int:prediction_id>")
def download_report(prediction_id):

    # Retrieve prediction from database
    record = get_prediction_by_id(prediction_id)

    # Check whether prediction exists
    if record is None:
        abort(404, description="Prediction not found")

    # Generate PDF
    pdf_buffer = generate_report(record)

    # Download PDF file
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=f"AutoSense_Report_{prediction_id}.pdf",
        mimetype="application/pdf"
    )


# Run Flask server
if __name__ == "__main__":
    app.run(debug=True)
