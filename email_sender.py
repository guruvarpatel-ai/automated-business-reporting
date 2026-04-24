import smtplib
import os
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


load_dotenv()



def send_report(report_filename):
    email_address = os.getenv("EMAIL_ADDRESS")
    email_password = os.getenv("EMAIL_PASSWORD")
    receiver = os.getenv("EMAIL_RECEIVER")


    # Create email
    msg = MIMEMultipart()
    msg["From"] = email_address
    msg["To"] = receiver
    msg["Subject"] = "Daily Sales Report — Automated"

    # Email body
    body = """
        Dear Sir/Ma'am,

        Please find attached today's automated sales report.
        Highlights are included in the report.
        Charts are attached for visual reference.
        Regards,
        Automated Reporting System
        """
    msg.attach(MIMEText(body, "plain"))

    def attach_file(filepath):
        with open(filepath, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={os.path.basename(filepath)}"
            )
            msg.attach(part)
        print(f"Attached: {filepath}")

    # Attach the report
    attach_file(report_filename)

    # Attach all charts
    charts_folder = "charts"
    for chart_file in os.listdir(charts_folder):
        if chart_file.endswith(".png"):
            attach_file(os.path.join(charts_folder, chart_file))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(email_address, email_password)
        server.sendmail(email_address, receiver, msg.as_string())
        server.quit()
        print("Email sent successfully!")

    except Exception as e:
        print(f" Email failed: {e}")

    return msg
send_report("reports/report.txt")



