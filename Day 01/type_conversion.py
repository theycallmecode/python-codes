# Implicit
a = 5
b = 2.5
c = a + b  # Implicit conversion from int to float
print(c)  # Output: 7.5

# Explicit
a = 5
b = "2.5"
c = a + float(b)  # Explicit conversion from string to float
print(c)  # Output: 7.5

# taking user input and converting types
num1 = int(input("Enter an integer: "))
num2 = float(input("Enter a float: "))
result = num1 + num2
print(f"The sum of {num1} and {num2} is {result}.")

# bool
flag = bool(input("Enter True or False: "))
print(f"The boolean value is: {flag}")

# list
my_list = list(input("Enter some values separated by space: ").split())
print(f"The list is: {my_list}")