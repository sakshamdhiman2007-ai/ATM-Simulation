
def main():
    # Initializing data
    current_balance = 1000.0
    transaction_record = []

    while True:
        print("\n====================")
        print("    ATM SYSTEM")
        print("====================")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")
        
        choice = input("\nSelect an option (1-5): ")

        if choice == '1':
            print(get_balance(current_balance))
            
        elif choice == '2':
            current_balance = deposit_money(current_balance, transaction_record)
            
        elif choice == '3':
            current_balance = withdraw_money(current_balance, transaction_record)
            
        elif choice == '4':
            show_statement(transaction_record)
            
        elif choice == '5':
            print("Thank you for using the ATM. Goodbye!")
            break
            
        else:
            print("[!] Invalid choice. Please try again.")


