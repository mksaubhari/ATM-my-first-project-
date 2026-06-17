pin=12345
balance=100000
entered_pin=int(input("Enter ATM pin:\n"))
choice=(1,2,3,4)
if entered_pin==pin:
    print("\n___ATM MENU___")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withrawl Money")
    print("4.Exit")
    choice=int(input("Enter your Choice 1,2,3,4\n"))
    if choice==1:
        print("Your Balance is",balance)
    elif choice==2:
        amount=int(input("Enter Amount to Deposit:"))
        balance+=amount
        print("New Balance is:",balance)
    elif choice==3:
        amount=int(input("Enter amount to Withrawl: "))
        if amount <=balance:
            balance-=amount
            print("Please collect your Cash")
            print("Remaining Balance",balance)
        else:
            print("Insufficient Balance")
    elif choice==4:
        print("Thanyou for using ATM")
    else:
        print("Invalid Choice")
else:
    print("Wrong PIN")