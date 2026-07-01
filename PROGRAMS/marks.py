marks = {}

x = int(input("Enter physics marks : "))
marks.update({"Physics" : x})
x = int(input("Enter Chemistry marks : "))
marks.update({"Chemistry" : x})
x = int(input("Enter Maths marks : "))
marks.update({"Maths" : x})

print(marks)