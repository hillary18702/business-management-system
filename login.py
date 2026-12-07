
from customers import users


def login():
    username = input("Enter username: ").strip().lower()
    password = input("Enter your password: ")

    for user in users:
        if username == user["username"] and password == user["password"]:
            print("Login successful!")
            print("Welcome", user["name"])
            print("Your role is:", user["role"])

            return user

    print("Username or password incorrect. Invalid login.")
    return None

