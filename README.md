# Python Auth System

A simple authentication system built in Python using a JSON file as a database.
This project is designed for learning purposes and is not intended for production use.

## Features
- User Signup and Login system
- Password hashing using SHA-256
- Data stored in a JSON file (no database required)

## How it works
User data is stored in a ```users.json``` file.
Passwords are hashed before being saved, so plain text passwords are never stored in the file.

## Tehchnologies Used
- Python 3
- ```json``` (for data storage)
- ```hashlib``` (for password hashing)

## How to Run
1. Make sure you have Python 3 installed on your machine.
2. Clone this repository or download the files. ```git clone https://github.com/Kieranmcm07/Python-Auth-System.git```
3. Run the ```login.py``` script. ```python login.py```

### Notes
- This project is for educational purposes only
- SHA-256 is used here for simplicity, but in real applications you should use stronger hashing methods like bcrypt

### Author
Made by Kieran (@Kieranmcm07)