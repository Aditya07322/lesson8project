# Take inputs from the user
base = int(input("Enter the base number: "))
n = int(input("Enter the power (n): "))

# Initialize the result variable to 1
result = 1

# Loop 'n' times to calculate the power
for i in range(n):
    result = result * base  # Or: result *= base

# Display the final answer
print(f"{base} raised to the power of {n} is: {result}")