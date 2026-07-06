from twilio.rest import Client

# Replace with your Twilio credentials
ACCOUNT_SID = "YOUR_ACCOUNT_SID"
AUTH_TOKEN = "YOUR_AUTH_TOKEN"
TWILIO_NUMBER = "YOUR_TWILIO_PHONE_NUMBER"

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def send_sms(phone_number, message):
    try:
        client.messages.create(
            body=message,
            from_=TWILIO_NUMBER,
            to=phone_number
        )
        return True
    except Exception as e:
        print(e)
        return False