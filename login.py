# Made by @Kieranmcm07

import json
import hashlib
import os

# Set the file name for storing user data in a JSON file format.

file_name = "users.json"


# load users from file
def load_users():
    if not os.path.exists(file_name):
        return {}

    with open(file_name, "r") as f:
        return json.load(f)


# save users to file
def save_users(users):
    with open(file_name, "w") as f:
        json.dump(users, f)


# hash password (basic)
def hash_pass(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Signup function

def signup(users):
    print("\nSignup")

    username = input("Username: ")

    if username in users:
        print("that username already exists")
        return users

    password = input("Password: ")

    users[username] = hash_pass(password)
    save_users(users)

    print("account created")
    return users

# Login function

def login(users):
    print("\nLogin")

    username = input("Username: ")
    password = input("Password: ")

    if username in users:
        if users[username] == hash_pass(password):
            print("login success")
        else:
            print("wrong password")
    else:
        print("user not found")

# Main function

def main():
    users = load_users()

    while True:
        print("\n1. signup")
        print("2. login")
        print("3. exit")

        choice = input("option: ")

        if choice == "1":
            users = signup(users)

        elif choice == "2":
            login(users)

        elif choice == "3":
            print("bye")
            break

        else:
            print("not a valid option")


main()