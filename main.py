
from login import login
from start_menu import start_menu


def main():

    logged_user = login()

    if logged_user:
        print("\n========== BUSINESS MANAGEMENT SYSTEM ==========")
        print("Welcome to the system,", logged_user["name"])
        print("Logged in as:", logged_user["role"])

        start_menu()

    else:
        print("Access denied!")


main()
