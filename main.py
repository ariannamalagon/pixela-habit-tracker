import requests
import time
from datetime import datetime
import json
from pixela_utils import add_pixel, delete_pixel, update_pixel, get_pixel  # Import all functions
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get Pixela credentials from environment variables
USERNAME = os.getenv("PIXELA_USERNAME")
TOKEN = os.getenv("PIXELA_TOKEN")
GRAPH_ID = os.getenv("PIXELA_GRAPH_ID")


def main():
    while True:  # Outer loop to restart on interrupt
        try:
            while True:
                print("\nPixela Habit Tracker CLI")
                print("1. Add pixel")
                print("2. Update pixel")
                print("3. Delete pixel")
                print("4. Get pixel info")
                print("5. Exit")
                choice = input("Enter choice (1-5): ").strip()

                if choice == "1":
                    add_pixel()
                elif choice == "2":
                    date = input("Enter date (YYYYMMDD): ").strip()
                    new_quantity = input("Enter new quantity of coding minutes: ").strip()
                    update_pixel(date, new_quantity)
                elif choice == "3":
                    date = input("Enter date (YYYYMMDD) to delete: ").strip()
                    delete_pixel(date)
                elif choice == "4":
                    date = input("Enter date (YYYYMMDD) to get info: ").strip()
                    get_pixel(date)
                elif choice == "5":
                    print("Exiting...")
                    return  # Exit the function entirely
                else:
                    print("Invalid choice. Try again.")
        except KeyboardInterrupt:
            print("\nScript interrupted. Restarting menu...")

if __name__ == "__main__":
    main()