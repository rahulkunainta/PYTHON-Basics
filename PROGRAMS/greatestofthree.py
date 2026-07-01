def find_largest_number(x1,x2,x3):
 if x1>=x2 and x1>=x3:
  return x1
 elif x2 >= x1 and x2>=x3:
  return x2
 else :
  return x3
x1 = int(input("Enter first digit : "))
x2 = int(input("Enter second digit : "))
x3 = int(input("Enter third digit : "))
largest_number = find_largest_number(x1,x2,x3)
print(f"The Largest number is : {largest_number}")
