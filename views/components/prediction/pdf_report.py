from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime


def generate_pdf(customer_data, prediction_result, ai_report):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("<b>FinGuard Credit Risk Assessment Report</b>", styles["Title"])
    )

    story.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            styles["Normal"],
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Customer Information</b>", styles["Heading2"]))

    for key, value in customer_data.items():

        story.append(
            Paragraph(f"<b>{key}</b> : {value}", styles["BodyText"])
        )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Prediction Result</b>", styles["Heading2"]))

    for key, value in prediction_result.items():

        story.append(
            Paragraph(f"<b>{key}</b> : {value}", styles["BodyText"])
        )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>AI Credit Assessment</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(ai_report.replace("\n", "<br/>"), styles["BodyText"])
    )

    doc.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf