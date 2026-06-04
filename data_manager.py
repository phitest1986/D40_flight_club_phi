### This class is responsible for talking to the Google Sheet.
import requests

SHEETY_DESTINATIONS = "https://api.sheety.co/d98ffd343bef0ddf3e737d15c51489b9/flightTracker/destinations"
SHEETY_MEMBERS      = "https://api.sheety.co/d98ffd343bef0ddf3e737d15c51489b9/flightTracker/members"

class DataManager:
    def __init__(self):
        self.destination_data = []
        self.member_data = []

    def get_destination_data(self):
        response = requests.get(url=SHEETY_DESTINATIONS)
        if response.status_code == 200:
            data = response.json()
            self.destination_data = data["destinations"]
            return self.destination_data
        else:
            print("Uh oh, something went wrong fetching destinations!")
            return self.destination_data

    def get_member_data(self):
        response = requests.get(url=SHEETY_MEMBERS)
        if response.status_code == 200:
            data = response.json()
            self.member_data = data["members"]
            return self.member_data
        else:
            print("Uh oh, something went wrong fetching members!")
            return self.member_data