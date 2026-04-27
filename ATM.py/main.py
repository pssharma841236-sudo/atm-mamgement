from deposit import deposit_money
from withdraw import withdraw_money
from balance import show_balance
from statement import show_statement

def atm():
    while True:
        print("\n1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice.isdigit():
            choice = int(choice)

            if choice == 1:
                show_balance()

            elif choice == 2:
                deposit_money()

            elif choice == 3:
                withdraw_money()

            elif choice == 4:
                show_statement()

            elif choice == 5:
                print("Thank you for using ATM.")
                break

            else:
                print("Invalid choice.")

        else:
            print("Invalid input.")

# Function call
atm()