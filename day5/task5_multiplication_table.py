number = int(input("enter number:"))

print("-----Multiplication table of-----",number)

for i in range(1, 11):
  result = number * i
  print(f"{number} x {i} = {result}")