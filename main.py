import auth
import account

def menu():
    while True:
        
        print("       ATM MACHINE      ")
        
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            account.check_balance()
        elif choice == "2":
            account.deposit()
        elif choice == "3":
            account.withdraw()
        elif choice == "4":
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice")

# program start
if auth.login():
    menu()