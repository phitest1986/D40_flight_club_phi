### FLIGHT SCRAPER AND NOTIFICATION APP ###

from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager


# Todo 1: Pull data from Google Sheets
my_data_manager = DataManager()         # Making my own instance/object of the class DataManager()
# sheet_data=my_data_manager.get_destination_data()
destinations = my_data_manager.get_destination_data()
user_list = my_data_manager.get_member_data()
# print(sheet_data[0].keys())   # Sheety renames the columns. So need to print the
                              # first row's keys so you can see exactly what to type in below

# Todo 2: Scrape Google flights with serpapi to verify.
my_flight_search = FlightSearch()  # Making my own instance/object of the class FlightSearch()
my_notification_manager = NotificationManager()

for row in destinations:                  # Getting data for each destination
    price_limit = row['lowestPrice']
    city = row['city']
    destination = row['iataCode']
    from_date = row['startingDate']
    to_date = row['endingDate']

    flight = my_flight_search.get_flight(   # Passing parameters to the method & getting flight data
        origin='LIS',
        destination=destination,
        departure_date=from_date,
        return_date=to_date
    )
    # The Comparison Logic
    print(f"Checking flights for {row['city']} from {row['startingDate']} to {row['endingDate']}:")
    if flight:                              # if flight has data, then proceed
        current_price = flight["price"]

        if current_price <= price_limit:
            deal=f"✅ DEAL FOUND! Flight to {city} is only ${current_price}!"
            print(deal)
            print()

            # Todo 4: Host in Github.
            # Todo 5: Send text using Gmail SMTP
            my_notification_manager.send_emails(users=user_list, content=deal)

        else:
            print(f"❌ No deal. Current. price (${current_price}) is above your limit (${price_limit}).")
            print()
    else:
        print(f"❌ Could not find any flight data for {city}. Try again later.")
        print()
