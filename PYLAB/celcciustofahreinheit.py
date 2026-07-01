# Function to convert Celsius to Fahrenheit

# Print header
print("Celcius\tFahreniet")
print("------------------")

# Loop through Celsius values from 0 to 15 and print their Fahrenheit equivalents
for c in range(0,16):
    f = (c*9/5) + 32  
    print(f"{c} \t {f:.2f}")