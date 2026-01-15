import requests
import time  # Added this import for sleep
from datetime import datetime
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Constants 
PIXELA_ENDPOINT = "https://pixe.la/v1/users"
USERNAME = os.getenv("PIXELA_USERNAME")
TOKEN = os.getenv("PIXELA_TOKEN")
GRAPH_ID = "codingtracker"
REQUEST_HEADERS = {"X-USER-TOKEN": TOKEN}
PIXEL_ENDPOINT = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}"

def add_pixel():
    """
    Adds a coding-time entry to the Pixela habit tracker.
    Prompts user for date (YYYYMMDD) and minutes coded,
    then submits the data via Pixela API with retry logic.
    Includes validation for date and quantity.
    """
    while True:
        date = input("Enter date (YYYYMMDD): ").strip()
        if len(date) != 8:
            print("Error: Date must be exactly 8 digits in YYYYMMDD format. Try again.")
            continue
        try:
            # Validate as a real date
            datetime.strptime(date, "%Y%m%d")
            break
        except ValueError:
            print("Error: Invalid date. Ensure it's a real date in YYYYMMDD format. Try again.")
    
    while True:
        quantity_input = input("Enter quantity of coding minutes: ").strip()
        try:
            quantity = int(quantity_input)
            if quantity <= 0:
                raise ValueError("Quantity must be positive.")
            break
        except ValueError:
            print("Error: Quantity must be a positive integer. Try again.")
    
    pixel_data = {
        "date": date,
        "quantity": str(quantity)  # Ensure it's a string for API
    }

    max_retries = 5  # Retry up to 5 times
    for attempt in range(max_retries):
        response = requests.post(url=PIXEL_ENDPOINT, json=pixel_data, headers=REQUEST_HEADERS)
        if response.status_code == 200 and response.json().get("isSuccess"):
            print("Pixel added successfully!")
            print(response.text)
            return
        elif "isRejected" in response.json() and response.json()["isRejected"]:
            print(f"Request rejected (attempt {attempt + 1}/{max_retries}). Retrying in 2 seconds...")
            time.sleep(2)  # Wait before retrying
        else:
            print("Error:", response.text)
            return
    
    print("Failed after multiple retries. Check your inputs or become a Pixela supporter.")

def delete_pixel(date):
    """
    Deletes a pixel for the given date.
    """
    url = f"{PIXEL_ENDPOINT}/{date}"
    max_retries = 5
    for attempt in range(max_retries):
        response = requests.delete(url=url, headers=REQUEST_HEADERS)
        if response.status_code == 200:
            print("Pixel deleted successfully!")
            print(response.text)
            return
        elif response.json().get("isRejected"):
            print(f"Request rejected (attempt {attempt + 1}/{max_retries}). Retrying in 2 seconds...")
            time.sleep(2)
        else:
            print("Error deleting pixel:", response.text)
            return
    print("Failed after multiple retries. Check your inputs or become a Pixela supporter.")

def update_pixel(date, new_quantity):
    """
    Updates the quantity for a pixel on the given date.
    """
    url = f"{PIXEL_ENDPOINT}/{date}"
    pixel_data = {"quantity": new_quantity}
    max_retries = 5
    for attempt in range(max_retries):
        response = requests.put(url=url, json=pixel_data, headers=REQUEST_HEADERS)
        if response.status_code == 200:
            print("Pixel updated successfully!")
            print(response.text)
            return
        elif response.json().get("isRejected"):
            print(f"Request rejected (attempt {attempt + 1}/{max_retries}). Retrying in 2 seconds...")
            time.sleep(2)
        else:
            print("Error updating pixel:", response.text)
            return
    print("Failed after multiple retries. Check your inputs or become a Pixela supporter.")

def get_pixel(date):
    """
    Retrieves data for a pixel on the given date.
    """
    url = f"{PIXEL_ENDPOINT}/{date}"
    max_retries = 5
    for attempt in range(max_retries):
        response = requests.get(url=url, headers=REQUEST_HEADERS)
        if response.status_code == 200:
            data = response.json()
            print(f"Pixel data for {date}: {data['quantity']} minutes coded.")
            return
        elif response.json().get("isRejected"):
            print(f"Request rejected (attempt {attempt + 1}/{max_retries}). Retrying in 2 seconds...")
            time.sleep(2)
        else:
            print("Error retrieving pixel:", response.text)
            return
    print("Failed after multiple retries. Check your inputs or become a Pixela supporter.")