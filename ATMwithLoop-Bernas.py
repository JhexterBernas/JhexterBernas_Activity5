Bernas_balance = 1000.0

while True:
    print("\n=== Simple ATM Menu ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")


    choice = input("Please select an option (1-4): ")

    if choice == '1':
        print(f"\nYour current balance is: ₱{Bernas_balance:.2f}")

    elif choice == '2':
        Bernas_deposit = float(input("\nEnter amount to deposit: ₱"))
        if Bernas_deposit > 0:
            Bernas_balance += Bernas_deposit
            print(f"Successfully deposited ₱{Bernas_deposit:.2f}. New balance: ₱{Bernas_balance:.2f}")
        else:
            print("Invalid amount. Please enter a positive number.")

    elif choice == '3':
        Bernas_withdrawal = float(input("\nEnter amount to withdraw: ₱"))
        if 0 < Bernas_withdrawal <= Bernas_balance:
            Bernas_balance -= Bernas_withdrawal
            print(f"Successfully withdrew ₱{Bernas_withdrawal:.2f}. New balance: ₱{Bernas_balance:.2f}")
        elif Bernas_withdrawal > Bernas_balance:
            print("Transaction failed: Insufficient funds.")
        else:
            print("Invalid amount. Please enter a positive number.")

    elif choice == '4':
        print("\nThank you for using the ATM. Goodbye!")
        break

    else:
        print("\nInvalid choice. Please select a number from 1 to 4.")