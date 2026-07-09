import smtplib
from email.message import EmailMessage

sender_email = "sushma.w.k17@gmail.com"
app_password = "xqzfqipdzhgirqyz"   # no spaces
receiver_email = "dhiraj.aiworkspace@gmail.com"

msg = EmailMessage()
msg["Subject"] = "Test Email from Python"
msg["From"] = sender_email
msg["To"] = receiver_email
msg.set_content("Hello! This email was sent using Python.")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(sender_email, app_password)
    smtp.send_message(msg)

print("Email sent successfully!")
#go  to new terminal-> type python send_email.py and press enter