import os

# --- Twilio Configuration for SMS Alerts ---
# Your Twilio Account SID - stored as an environment variable
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
# Your Twilio Auth Token - stored as an environment variable
TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')
# Your Twilio Phone Number - stored as an environment variable
TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER')

# --- Recipient Configuration ---
# The phone number to send the alert to - stored as an environment variable
RECIPIENT_PHONE_NUMBER = os.environ.get('RECIPIENT_PHONE_NUMBER')

# --- Check if all environment variables are set ---
if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, RECIPIENT_PHONE_NUMBER]):
    raise EnvironmentError("One or more required environment variables are not set. Please check your configuration.")