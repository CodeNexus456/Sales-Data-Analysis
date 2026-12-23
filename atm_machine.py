
# ATM Machine Program

balance = 10000
pin = 1234

print("====== WELCOME TO ATM ======")

user_pin = int(input("Enter your ATM PIN: "))

if user_pin == pin:

    while True:

        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your Balance is:", balance)

        elif choice == 2:
            amount = int(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Money Deposited Successfully!")
                print("Updated Balance:", balance)
            else:
                print("Invalid Amount!")

        elif choice == 3:
            amount = int(input("Enter withdrawal amount: "))

            if amount > 0 and amount <= balance:
                balance -= amount
                print("Please Collect Your Cash")
                print("Remaining Balance:", balance)

            elif amount > balance:
                print("Insufficient Balance!")

            else:
                print("Invalid Amount!")

        elif choice == 4:
            old_pin = int(input("Enter Old PIN: "))

            if old_pin == pin:
                new_pin = int(input("Enter New PIN: "))
                pin = new_pin
                print("PIN Changed Successfully!")
            else:
                print("Incorrect Old PIN!")

        elif choice == 5:
            print("====== MINI STATEMENT ======")
            print("Current Balance:", balance)

        elif choice == 6:
            print("Thank You for Using ATM!")
            break

        else:
            print("Invalid Choice! Please Try Again.")

else:
    print("Incorrect ATM PIN!")
