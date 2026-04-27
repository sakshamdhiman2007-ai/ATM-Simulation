def withdraw_money(balance, statement):
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("[ERROR] Invalid amount.")
    elif amount > balance:
        print("[ERROR] Insufficient funds!")
    else:
        balance -= amount
        statement.append(f"Withdraw: -{amount} Rs")
        print(f"[SUCCESS] Please collect your cash: {amount} Rs")
    return balance
