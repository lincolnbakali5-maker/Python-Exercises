def calculator():
    print("Welcome to Our Simple Calculator!")
    print("Instructions: Enter two numbers and an operator (+, -, *, /)")
    
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator: ")
    num2 = float(input("Enter second number: "))
    
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2 if num2 != 0 else "Error (Division by zero)"
    else:
        result = "Invalid Operator"
        
    print(f"Result: {result}")

