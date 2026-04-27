def show_statement(statement):
    print("\n--- TRANSACTION RECORD ---")
    if not statement:
        print("No transactions found.")
    else:
        for entry in statement:
            print(entry)
    print("--------------------------")
