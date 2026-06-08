balance =5000

print("Welcome to python ATM")
print("1.Check balance:")
print("2.withdraw_amount:")

choice = int(input("enter your choice(1,2):"))
            
if choice ==1:
    print("your balance:",balance)

elif choice==2:
    withdraw_amount=float(input("Enter amount to withdraw:"))

    if withdraw_amount <= balance:
        balance = balance - withdraw_amount
        print("Transation successful")
        print("Remainnig balnce",balance)
    else:
        print("Insafficiant balance")

        print("Invalid balance")