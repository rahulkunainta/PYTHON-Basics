def factorial(num):
    if num < 0:
        return "Factorial of negative number doesn't exist"
    elif num == 1 or num == 0:
        return 1
    else :
        fact = 1
        for i in range(1,num+1):
            fact *= i
        return fact
num = int(input("Enter a number :"))
print(f"Factorial of {num} is {factorial(num)}")