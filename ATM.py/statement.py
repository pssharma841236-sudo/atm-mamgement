import utils

def show_statement():
    if len(utils.transactions) == 0:
        print("No transactions yet.")
    else:
        print("\n--- Transaction History ---")
        for t in utils.transactions:
            print(t)