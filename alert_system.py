from twilio.rest import Client
import time
import config

# Cooldown period in seconds to prevent spamming
ALERT_COOLDOWN_SECONDS = 60
last_alert_time = 0

def send_alert(message):
    """
    Sends an SMS alert via Twilio, respecting a cooldown period.
    """
    global last_alert_time
    current_time = time.time()

    if current_time - last_alert_time < ALERT_COOLDOWN_SECONDS:
        # print("Cooldown active. Skipping alert.")
        return

    # Ensure Twilio credentials are configured
    if not all([config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN, config.TWILIO_PHONE_NUMBER, config.RECIPIENT_PHONE_NUMBER]):
        print("Twilio credentials or recipient number not fully configured. Skipping alert.")
        return

    print("Attempting to send SMS alert via Twilio...")

    try:
        client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)
        
        sms_message = client.messages.create(
            to=config.RECIPIENT_PHONE_NUMBER,
            from_=config.TWILIO_PHONE_NUMBER,
            body=message
        )
        
        last_alert_time = current_time
        print(f"SMS alert sent successfully! Message SID: {sms_message.sid}")

    except Exception as e:
        print(f"An error occurred while sending the Twilio SMS: {e}")