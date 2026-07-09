import smtplib
from email.message import EmailMessage
sender_email = "sushma.w.k17@gmail.com"
app_password = "lkrmcnnvgbdxeova"
receiver_email = input("Enter receiver email: ")
subject = input("Enter subject: ")
message = input("Enter message: ")
msg = EmailMessage()
msg["Subject"] = subject
msg["From"] = sender_email
msg["To"] = receiver_email
msg.set_content(message)
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(sender_email, app_password)
    smtp.send_message(msg)

print("Email sent successfully!")
