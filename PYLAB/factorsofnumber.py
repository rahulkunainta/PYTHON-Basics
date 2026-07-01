#write a program to find factors of a given number
def factors(num):
    for i in range(1,num+1):
        if(num%i==0):
            print(i)
num=int(input("Enter a number : "))
factors(num)