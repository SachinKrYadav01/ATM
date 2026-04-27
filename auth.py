import data

def login():
    user_data = data.load_data()
    attempts = 3

    while attempts > 0:
        pin = input("Enter PIN: ")
        if pin == user_data["pin"]:
            print("Login Successful")
            return True
        else:
            attempts -= 1
            print("Wrong PIN. Attempts left:", attempts)

    print("Card Blocked")
    return False