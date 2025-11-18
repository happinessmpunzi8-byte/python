correct_pin = "1234"
balance = 1000.0
attempts = 3

                    while attempts > 0:
  pin = input("Enter your PIN: ")
                    if pin == correct_pin:
         print("PIN accepted. Welcome!")
        break
                    else:
        attemps -= 1
            print(f"Incorrect PIN. Attemps left: {attemps}")
                    if attemps == 0:
            print("Too many incorrect attemps.Account locked. ")
            exit()

                     while True:
            print("\n===ATM MENU===")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            choice = input("Choose an option(1-4): ")

                   if choice =="1":
                print(f"Your current balance is: R{balance}")

                   elif choice == "2":
                    amount = float(input("Enter amount to deposit: "))
                    amount > 0
                    balance += amount
                    print(f"Deposit successful! New balance: R{balance}")
                    else:
                        print("Invalid amount")

                        elif choice =="3:"
                        amount = float(input("Enter amount to to withdraw"))
                        if 0 < amount <= balance:
                            balance -=amount
                            print(f"Withdrawal successful! New balance: R{balance}")
                    else:
                        print("Invalid amount or insufficient balance. ")

                    elif choice =="4":
                        print("Thank you for using the ATM . Goodbye!")
                            break
                    else:
                        print("Invalid option. Please choose between 1-4. ")

