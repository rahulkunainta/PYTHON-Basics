# Function to check for leap year
'''def is_leap_year(year):
    if (year % 4 == 0):
        if (year % 100 == 0):
            if (year % 400 == 0):
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# Read input from the user
year = int(input("Enter a year: "))

# Check and print if it's a leap year or not
if is_leap_year(year):
    print("leap year")
else:
    print("not a leap year")'''
def leep(year):
    if (year % 4 ==0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else :
        return False
year = int(input("Enter a year:"))
if leep(year):
    print(f"{year} is a leep year")
else :
    print(f"{year} is not leep year")