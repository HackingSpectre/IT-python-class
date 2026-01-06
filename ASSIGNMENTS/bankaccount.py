balance = 0.0  

while True:
    print("\nBank Account Simulator")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print(f"Deposited ${amount:.2f}")
        else:
            print("Amount must be positive.")

    elif choice == "2":
        amount = float(input("Withdraw amount: "))
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > balance:
            print("Insufficient funds.")
        else:
            balance -= amount
            print(f"Withdrew ${amount:.2f}")

    elif choice == "3":
        print(f"Current balance: ${balance:.2f}")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-4.")
