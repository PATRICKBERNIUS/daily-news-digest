import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import sys
from llm_summary import load_summary
from config import USER_NAME, ENV



env_path = ENV
load_dotenv(dotenv_path=env_path)
GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")



def build_email(link):

    summary = load_summary()

    message = f"""Your daily news digest is ready! Here is the summary:

    {summary}

    Access the full articles here: {link}"""

    msg = MIMEText(message)
    msg["Subject"] = f"Daily News for {USER_NAME}"
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = GMAIL_ADDRESS

    return msg

def send_email(msg):

    if not GMAIL_APP_PASSWORD:
        print("No Gmail App Password set. Set it in the .env file.")
        return False

    #connect to server
    with smtplib.SMTP("smtp.gmail.com", 587) as con:
        con.starttls()
        con.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        con.sendmail(GMAIL_ADDRESS, GMAIL_ADDRESS, msg.as_string())
        return True



if __name__ == "__main__":
    link = sys.argv[1]
    test_msg = build_email(link)
    if not send_email(test_msg):
        send_email(test_msg)
        print("Digest email sent")
    else:
        print("Email not sent.")