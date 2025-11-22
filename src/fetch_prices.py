import requests
from datetime import datetime, timedelta
from config import ORIGIN, DESTINATION, CURRENCY, KIWI_API_KEY

def get_flight_price():
    url = "https://api.tequila.kiwi.com/v2/search"

    headers = {
        "apikey": KIWI_API_KEY
    }

    params = {
        "fly_from": ORIGIN,
        "fly_to": DESTINATION,
        "date_from": (datetime.utcnow() + timedelta(days=1)).strftime("%d/%m/%Y"),
        "date_to": (datetime.utcnow() + timedelta(days=30)).strftime("%d/%m/%Y"),
        "curr": CURRENCY,
        "limit": 1,
        "sort": "price",
        "one_for_city": 1
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        raise Exception(f"Kiwi API error: {response.text}")

    data = response.json()

    if not data.get("data"):
        raise Exception("No flights found.")

    flight = data["data"][0]
    price = flight["price"]

    return {
        "collected_at": datetime.utcnow().isoformat(),
        "origin": ORIGIN,
        "destination": DESTINATION,
        "price": float(price),
        "currency": CURRENCY
    }

