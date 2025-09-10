# Write a program to find remainder when a number is divided by 2?

a = int(input("Enter the Dividend: "));

b = int(input("Enter the Divisor: "));

# Using modulus operator
# rem = a % b;

# Using Operators
c = int(a / b);
rem = a - b * c;

print("Reminder is: ",rem);
