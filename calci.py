def addition(a, b):
    return a + b

def subtraction(a, b):
    return a-b

def multiplication(a, b):
    return a*b

def division(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a/b

def modulus(a,b):
    return a%b

def exponent(a,b):
    return a**b

def floor_division(a,b):
    if b == 0:
        return "Error! Division by zero."
    return a//b

def square(a):
    return a*a

def cube(a):
    return a*a*a

def square_root(a):
    if a < 0:
        print("Error! Square root of negative number.")
        return None
    return a**0.5

def cube_root(a):
    if a < 0:
        return -(-a)**(1/3)
    return a**(1/3)

def percentage(a, b):
    if b == 0:
        return "Error! Division by zero."
    return (a / b) * 100



print("Welcome to the Calculator!")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Select operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. Exponent")
print("7. Floor Division")
print("8. Square")
print("9.Cube")
print("10. Square Root")
print("11. Cube Root")
print("12. Percentage")

choice = input("Enter choice (1-12):")

if choice in ['1', '2', '3', '4', '5', '6', '7']:

    if choice == '1':
        print("The result is: ", addition(a, b))
    elif choice == '2':
        print("The result is: ", subtraction(a, b))
    elif choice == '3':
        print("The result is: ", multiplication(a, b))
    elif choice == '4':
        print("The result is: ", division(a, b))
    elif choice == '5':
        print("The result is: ", modulus(a, b))
    elif choice == '6':
        print("The result is: ", exponent(a, b))
    elif choice == '7':
        print("The result is: ", floor_division(a, b))
elif choice in ['8', '9', '10', '11']:
    if choice == '8':
        print("The square of", a, "is:", square(a))
        print("The square of", b, "is:", square(b))
    elif choice == '9':
        print("The cube of", a, "is:", cube(a))
        print("The cube of", b, "is:", cube(b))
    elif choice == '10':
        print("The square root of", a, "is:", square_root(a))
        print("The square root of", b, "is:", square_root(b))
    elif choice == '11':
        print("The cube root of", a, "is:", cube_root(a))
        print("The cube root of", b, "is:", cube_root(b))
elif choice == '12':
    print("The percentage of", a, "over", b, "is:", percentage(a, b), "%")

else:
    print("Invalid input")
# Simple Calculator Program

    

    