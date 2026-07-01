import math 
# Initialize variables
x = 0
step = 0.2
end = 10
# Print Header
print(f"{'x' :>10}{'sin(x)':>10}{'cos(x)':>10}{'tan(x)':>10}")

# While Loop to calculate the value of sin(x),cos(X) and tan(x) from 0 to 10

while x <= 3:
    Sin_x = math.sin(x)
    Cos_x = math.cos(x)
    Tan_x = math.tan(x)

  # Print the values
    print(f"{x:>5.1f}{Sin_x:>10.1f}{Cos_x:>10.1f}{Tan_x:>10.1f}")

# Increment x by the step Size
    x += step 
