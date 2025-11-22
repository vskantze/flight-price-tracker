import os
from dotenv import load_dotenv

load_dotenv()

KIWI_API_KEY = os.getenv("KIWI_API_KEY")

ORIGIN = "GOT"
DESTINATION = "LIS"
CURRENCY = "EUR"

DB_PATH = os.path.join("data", "prices.db")
