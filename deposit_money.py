def deposit_money(balance, statement):
    amount = float(input("Enter amount to deposit: "))
    if amount > 0:
        balance += amount
        statement.append(f"Deposit: +{amount} Rs")
        print(f"[SUCCESS] {amount} Rs deposited.")
    else:
        print("[ERROR] Invalid amount.")
    return balance
