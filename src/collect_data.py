from database import create_tables, insert_price
from fetch_prices import get_flight_price

def main():
    # Make sure database exists
    create_tables()

    # Fetch one data point
    data = get_flight_price()

    # Insert into database
    insert_price(
        data["collected_at"],
        data["origin"],
        data["destination"],
        data["price"],
        data["currency"]
    )

    print("Inserted price:", data)

if __name__ == "__main__":
    main()
