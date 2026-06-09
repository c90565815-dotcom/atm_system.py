pin = "1234"
balance = 5000

entered_pin = input("Enter PIN: ")

if entered_pin == pin:

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Balance =", balance)

        elif choice == "2":
            amount = int(input("Deposit amount: "))
            balance += amount
            print("Updated Balance =", balance)

        elif choice == "3":
            amount = int(input("Withdraw amount: "))
            if amount <= balance:
                balance -= amount
                print("Updated Balance =", balance)
            else:
                print("Insufficient Balance")

        elif choice == "4":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")

else:
    print("Wrong PIN")
