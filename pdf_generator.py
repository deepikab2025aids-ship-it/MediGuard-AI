from reportlab.pdfgen import canvas
from reportlab.lib.colors import blue

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime


# ===========================
# Manual Report
# ===========================

def generate_pdf(name, age, medicine, dosage, result):

    filename = f"{name}_report.pdf"

    c = canvas.Canvas(filename)

    # Title
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(blue)
    c.drawString(150, 800, "MediGuard AI")

    c.setFont("Helvetica", 14)
    c.setFillColorRGB(0, 0, 0)
    c.drawString(180, 780, "Prescription Report")

    # Patient Details
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 740, "Patient Details")

    c.setFont("Helvetica", 11)
    c.drawString(70, 720, f"Name : {name}")
    c.drawString(70, 700, f"Age : {age}")

    # Medicine Details
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 660, "Medicine Details")

    c.setFont("Helvetica", 11)
    c.drawString(70, 640, f"Medicine : {medicine}")
    c.drawString(70, 620, f"Dosage : {dosage} mg")

    # Interaction
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 580, "Interaction Analysis")

    c.setFont("Helvetica", 11)
    c.drawString(70, 560, result)

    c.save()

    return filename


# ===========================
# Prescription Scanner Report
# ===========================

def generate_scan_report(filename, medicines, details_list):

    pdf = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b>MediGuard AI Scan Report</b>", styles["Title"])
    )

    elements.append(
        Paragraph(
            f"Generated On: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph("<br/>", styles["Normal"])
    )

    for medicine, details in zip(medicines, details_list):

        elements.append(
            Paragraph(
                f"<b>Medicine:</b> {medicine}",
                styles["Heading2"]
            )
        )

        elements.append(
            Paragraph(
                details.replace("\n", "<br/>"),
                styles["BodyText"]
            )
        )

        elements.append(
            Paragraph("<br/>", styles["Normal"])
        )

    pdf.build(elements)

    return filename