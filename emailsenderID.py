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
df = pd.read_excel('id.xlsx')

# Email-related column names to inspect for recipients (supports multiple naming styles)
EMAIL_COLUMNS = [
    "email",
    "email2",
]

# Function to send an email
def send_email(to_emails, id, room):
    subject = "Потвърждение на регистрация за участие в \"Питагор Junior\" 2026 г."
    
    # Email template
    body = f"""
    Уважаеми родители,

    Във връзка с провеждането на състезанието \"Питагор Junior\", Ви уведомяваме следното:
    Вашето дете, {name}, следва да се яви на 14.02.2026 г. /събота/ от 09:30 часа във фоайето на училището на вход "А".
    Разпределено е в стая номер {room}.
    
    Необходимо е да носи със себе си:
    - комплект цветни моливи
    - 2 графитни молива
    - гума
    - шише с вода.

    Детето се предава на родителите след 11:00 часа на вход "А" на училището.

    Входящият номер, с който детето ви участва в класирането (и по ваше желание в приема за 1. клас) е:
    {id}.
    Моля, запазете го за бъдещи справки.

    С уважение,
    ЧСУ "Питагор"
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
    id = row.get('id')
    room = row.get('room')
    name = row.get('name')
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

    if True:#use the next comment for validating emails separately #input("send email to " + ", ".join(recipient_emails) + ", ID: " + str(id) + " (y/n)? ") == 'y':
        send_email(recipient_emails, id, room)
    else:
        print("Skipping", ", ".join(recipient_emails))
print("finished sending emails")