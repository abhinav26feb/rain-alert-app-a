import requests
from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()
# Environment variables (SAFE way)
API_KEY = os.getenv("OWM_API_KEY")
ACCOUNT_SID = os.getenv("TWILIO_SID")
AUTH_TOKEN = os.getenv("TWILIO_TOKEN")
FROM_NUMBER = os.getenv("TWILIO_FROM")
TO_NUMBER = os.getenv("MY_NUMBER")

MY_LAT = 28.422058
MY_LONG = 77.845993

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"


def will_it_rain():
    params = {
        "lat": MY_LAT,
        "lon": MY_LONG,
        "appid": API_KEY,
        "cnt": 4,
    }

    response = requests.get(OWM_ENDPOINT, params=params)
    response.raise_for_status()
    data = response.json()

    for hour_data in data["list"]:
        condition_code = hour_data["weather"][0]["id"]
        if condition_code < 700:
            return True
    return False


def send_alert():
    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    message = client.messages.create(
        body="🌧️ Rain Alert! Don't forget your umbrella!",
        from_=FROM_NUMBER,
        to=TO_NUMBER
    )

    print("Message Sent:", message.sid)


if __name__ == "__main__":
    if will_it_rain():
        print("Rain Alert! Bring an umbrella ☔")
        # send_alert()  # Uncomment when ready
    else:
        print("No rain today 🌤️")