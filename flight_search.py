import os
from dotenv import load_dotenv
from serpapi import GoogleSearch

load_dotenv()

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self.serpapi_key = os.getenv("SERPAPI_KEY")
        if not self.serpapi_key:
            print("WARNING: SERPAPI_KEY not found in environment variables!")

    def get_flight(self, origin, destination, departure_date, return_date):
        params = {
            # 'engine': 'google_flights',
            'engine': 'google_travel_explore',
            'departure_id':origin,
            'arrival_id':destination,
            # 'outbound_date': departure_date,
            'start_date': departure_date,
            # 'return_date': return_date,
            'end_date': return_date,
            'currency':'USD',
            'hl':'en',
            'api_key': self.serpapi_key
            }
        search=GoogleSearch(params)     # This code does 2 things:
                                        # 1. Calling a constructor function "GoogleSearch"
                                        # 2. Creating my instance "search"

        results=search.get_dict()   # Using this method to do request to an endpoint.
                                    # Gets the json data, converts the data to dictionary
                                    # and puts the data into variable 'results'
        # ⬇️ ADD THIS LINE HERE TO DEBUG ⬇️
        print(f"DEBUG {destination} JSON: {results}")

        flight_results = results.get("flights", [])

        try:
            if flight_results:
                # The first item in explore_results is automatically the absolute cheapest deal found in that date window
                cheapest_deal = flight_results[0]

                return {
                    "price": cheapest_deal.get("price"),
                    "destination": destination,
                    # We grab the actual real travel dates found by the API
                    "departure_date": results.get("start_date"),
                    "return_date": results.get("end_date")
                }
            else:
                return None
        except (IndexError, KeyError):
            # print(f"No flight found for {destination}.")
            return None

