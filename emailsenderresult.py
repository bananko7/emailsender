import pandas as pd
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Gmail account credentials
EMAIL_ADDRESS = "" # Use your regular Gmail address
EMAIL_PASSWORD = ""  # NEEDS A GMAIL APP PASSWORD, not the regular password !!!

# Gmail SMTP server details
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587  # TLS port

# Read the table with unique ID and emails (adjust path and format as needed)
df = pd.read_excel('results1.xlsx')

# Email-related column names to inspect for recipients (supports multiple naming styles)
EMAIL_COLUMNS = [
    "email",
    "email2",
]

# Function to send an email
def send_email(to_emails, result, name):
    subject = "Резултат от участие в \"Питагор Junior\" 2026 г."
    
    # Email template
    body = f"""
Уважаеми родители,

резултатът на Вашето дете {name}, на състезанието Питагор "Junior", е {result} точки от 40 точки.

Дните определени за контестации са 23-25.02.2026 г. при предварително записване в офиса на училището - тел. 02 423 23 27.

Благодарим за участието.

Ръководството на ЧСУ "Питагор"
    """
    
    # Create the email
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = ", ".join(to_emails)
    msg['Subject'] = subject

    # Add body to email
    msg.attach(MIMEText(body, 'plain'))

    # Send the email
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()  # Secure the connection
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to_emails, msg.as_string())
        print(f"Email sent to {to_emails}")
    except Exception as e:
        print(f"Error sending email to {to_emails}: {str(e)}")

# Loop through the table and send emails
for index, row in df.iterrows():
    name = row.get('name')
    result = row.get('result')
    # Collect up to two distinct email addresses, skipping blanks
    recipient_emails = []
    for column in EMAIL_COLUMNS:
        email_value = row.get(column)
        if pd.notnull(email_value):
            cleaned_email = str(email_value).strip()
            if cleaned_email and cleaned_email not in recipient_emails:
                recipient_emails.append(cleaned_email)

    if not recipient_emails:
        print("No valid email found for row", index)
        continue

    if True:#use the next comment for validating emails separately #input("send email to " + ", ".join(recipient_emails) + ", result: " + str(result) + " (y/n)? ") == 'y':
        send_email(recipient_emails, result, name)
    else:
        print("Skipping", ", ".join(recipient_emails))
print("finished sending emails")