'''def fibonacci(n):
    a = 0
    b = 1
    for i in range(n):
      print(a)
      a = b
      b = a+b
n = int(input("Enter a number :"))
fibonacci(n)'''


n = int(input("Enter a number :"))
n1 = 0
n2 = 1
next_term = 1
count = 1
while count <= n:
    print(next_term, end = "")
    count += 1
    n1, n2 = n2, next_term
    next_term = n1 + n2
    print()
