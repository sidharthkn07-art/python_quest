balance = 5000
while True:
    print("\n----BANK ATM----")
    print("1.Check balance")
    print("2. Deposit money")
    print("3.Withdraw Money")
    print("4.Exit")

    choice = int(input("Enter your choice :"))
    if choice ==1:
        print("Your balance is :",balance)
    elif choice ==2:
        amount = int(input("Enter Deposit amount :"))
        if amount >0:
            balance = balance + amount
            print("money deposited successfully")
            print("current balance :",balance)
        else:
            print("invalid amount !!")
    elif choice == 3:
                amount = int(input("Enter withdrawal amount :"))
                if amount > 0 and amount <=balance:
                     balance = balance - amount
                     print("please collect your money ..")
                     print("Remaining balance:",balance)
                else:
                     print("invalid balance!!")
    elif choice == 4:
         print("Thank you")
         break
    else:
         print("invalid choice !!")






