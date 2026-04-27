import data

def check_balance():
    user_data = data.load_data()
    print("Available Balance:", user_data["balance"])

def deposit():
    user_data = data.load_data()
    amount = int(input("Enter amount to deposit: "))

    if amount <= 0:
        print("Invalid amount")
        return

    user_data["balance"] += amount
    data.save_data(user_data)
    print("Deposit Successful")

def withdraw():
    user_data = data.load_data()
    amount = int(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Invalid amount")
    elif amount > user_data["balance"]:
        print("Insufficient Balance")
    else:
        user_data["balance"] -= amount
        data.save_data(user_data)
        print("Please collect your cash")