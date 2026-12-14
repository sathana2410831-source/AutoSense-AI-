
from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4


def generate_report(record):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    styles["Title"].textColor = colors.HexColor("#0369a1")
    styles["Heading2"].textColor = colors.HexColor("#0369a1")

    # Report title
    elements.append(
        Paragraph("AutoSense AI", styles["Title"])
    )

    elements.append(
        Paragraph(
            "Intelligent Vehicle Fault Detection System",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph("Engine Fault Analysis Report", styles["Normal"])
    )

    elements.append(Spacer(1, 20))

    # Prediction information
    elements.append(
        Paragraph(
            f"<b>Prediction ID:</b> {record['id']}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Date and Time:</b> {record['timestamp']} UTC",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    # Sensor readings
    elements.append(
        Paragraph("Engine Sensor Readings", styles["Heading2"])
    )

    sensor_data = [
        ["Sensor Parameter", "Recorded Value"],
        ["Engine RPM", str(record["rpm"])],
        ["Lub Oil Pressure", str(record["oil_pressure"])],
        ["Fuel Pressure", str(record["fuel_pressure"])],
        ["Coolant Pressure", str(record["coolant_pressure"])],
        ["Lub Oil Temperature", str(record["oil_temp"])],
        ["Coolant Temperature", str(record["coolant_temp"])]
    ]

    table = Table(sensor_data, colWidths=[260, 150])

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#0369a1")),

        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),

        ("FONTNAME", (0, 0), (-1, 0),
         "Helvetica-Bold"),

        ("ALIGN", (1, 0), (-1, -1), "CENTER"),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.whitesmoke, colors.HexColor("#e2e8f0")]),

        ("GRID", (0, 0), (-1, -1),
         0.5, colors.lightgrey),

        ("TOPPADDING", (0, 0), (-1, -1), 10),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 10)

    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    # Machine learning result
    elements.append(
        Paragraph("Machine Learning Prediction", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            f"Predicted Engine Condition: Class {record['prediction']}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    # Fault analysis
    elements.append(
        Paragraph("Fault Analysis", styles["Heading2"])
    )

    faults = record["faults"]

    if faults is None:

        elements.append(
            Paragraph(
                "Fault analysis was not recorded for this older prediction.",
                styles["Normal"]
            )
        )

    elif faults:

        elements.append(
            Paragraph(
                f"{len(faults)} Potential Issue(s) Detected",
                styles["Heading3"]
            )
        )

        for number, fault in enumerate(faults, start=1):

            system = escape(str(fault["system"]))

            elements.append(
                Paragraph(
                    f"{number}. {system}",
                    styles["Heading3"]
                )
            )

            details = [
                ("Possible Fault", fault["fault"]),
                ("Sensor Value", fault["value"]),
                ("Reason", fault["reason"]),
                ("Suggestion", fault["suggestion"])
            ]

            for label, value in details:

                elements.append(
                    Paragraph(
                        f"<b>{label}:</b> {escape(str(value))}",
                        styles["Normal"]
                    )
                )

                elements.append(Spacer(1, 5))

            elements.append(Spacer(1, 10))

    else:

        elements.append(
            Paragraph(
                "No unusual sensor readings detected.",
                styles["Normal"]
            )
        )

    # Disclaimer
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Note: This report is generated using machine learning "
            "and statistical sensor analysis. It is an educational "
            "prototype, not a confirmed mechanical diagnosis.",
            styles["Italic"]
        )
    )

    # Generate PDF
    pdf.build(elements)

    buffer.seek(0)

    return buffer
