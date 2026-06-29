import smtplib
import imghdr
from email.message import EmailMessage

EMAIL_SENDER = "your_email" #Enter your email address here
EMAIL_RECEIVER = "receiver_email" #Enter the receiver email address here
PASSWORD = "your_password" #Enter your email password here

def send_email(image_path):
    email_message = EmailMessage()
    email_message["Subject"] = "New customer showed up!"
    email_message.set_content("Hey, We just saw a new customer!")

    with open(image_path, "rb") as file:
        content = file.read()
    email_message.add_attachment(content, maintype="image", subtype=imghdr.what(None, content))

    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(EMAIL_SENDER, PASSWORD)
    gmail.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, email_message.as_string())
    gmail.quit()

if __name__  == "__main__":
    send_email(image_path="images/19.png")