print("simple calculator menu")
print("1.Add")
print("2.subtract")

choice = int(input("Enter your choice(1,2):"))

num1=float(input("enter first number:"))
num2=float(input("Enter second number:"))

if choice==1:
    result=num1 + num2
    print("result:",result)

elif choice==2:
     result=num1 - num2
     print("result:",result)

else:
    print("Invalide choice")