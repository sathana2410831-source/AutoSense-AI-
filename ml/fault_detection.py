
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_engine_data.csv")

# Sensor names and affected systems
sensor_info = {
    "Engine rpm": "Engine speed system",
    "Lub oil pressure": "Lubrication system",
    "Fuel pressure": "Fuel supply system",
    "Coolant pressure": "Cooling system",
    "lub oil temp": "Lubrication system",
    "Coolant temp": "Cooling system"
}

# Calculate statistical reference limits
lower_limits = df[list(sensor_info)].quantile(0.05)
upper_limits = df[list(sensor_info)].quantile(0.95)


def detect_faults(values):

    faults = []

    for sensor, value in zip(sensor_info, values):

        low = lower_limits[sensor]
        high = upper_limits[sensor]

        if value < low:

            faults.append({
                "system": sensor_info[sensor],
                "fault": f"Unusually low {sensor}",
                "value": value,
                "reason": f"Reading below {low:.2f}",
                "suggestion": f"Inspect {sensor_info[sensor]}"
            })

        elif value > high:

            faults.append({
                "system": sensor_info[sensor],
                "fault": f"Unusually high {sensor}",
                "value": value,
                "reason": f"Reading above {high:.2f}",
                "suggestion": f"Inspect {sensor_info[sensor]}"
            })

    return faults


# Test the fault detection module
if __name__ == "__main__":

    values = [800, 1.2, 6, 2.5, 78, 110]

    faults = detect_faults(values)

    if faults:

        print("\nPotential Issues Detected")
        print("--------------------------")

        for fault in faults:

            print("Affected System:", fault["system"])
            print("Possible Fault:", fault["fault"])
            print("Sensor Value:", fault["value"])
            print("Reason:", fault["reason"])
            print("Suggestion:", fault["suggestion"])
            print("--------------------------")

    else:

        print("No unusual sensor readings detected.")
