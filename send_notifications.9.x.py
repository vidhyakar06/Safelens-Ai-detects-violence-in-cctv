# /usr/bin/env python
# Download the twilio-python library from twilio.com/docs/libraries/python
from twilio.rest import Client
import config

# Your Account SID and Auth Token from config.py
client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)

def send_sms(body="Hello there!"):
    """
    Sends an SMS message using Twilio.
    """
    try:
        message = client.messages.create(
            to=config.RECIPIENT_PHONE_NUMBER,
            from_=config.TWILIO_PHONE_NUMBER,
            body=body
        )
        print(f"Message sent successfully! SID: {message.sid}")
    except Exception as e:
        print(f"Error sending message: {e}")

if __name__ == "__main__":
    send_sms()