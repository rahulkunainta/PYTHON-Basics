'''def pattern(n):
    for i in range(1, n+1):
        print('*' * i)
n = int(input("Enter a number: "))
pattern(n)  '''      

def pattern(n):
    for i in range(n, 0, -1):
        print('*' * i)
n = int(input("Enter a number: "))
pattern(n)        