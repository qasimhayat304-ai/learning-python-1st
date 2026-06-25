"""
Smart Calculator by Mohd Hayat
GitHub: hayat-ai-eng
Day 1 Project - June 26, 2026
"""

def add(num1, num2):
    """Returns addition of two numbers"""
    return num1 + num2

def subtract(num1, num2):
    """Returns subtraction of two numbers"""
    return num1 - num2

def multiply(num1, num2):
    """Returns multiplication of two numbers"""
    return num1 * num2

def divide(num1, num2):
    """Returns division of two numbers with zero-check"""
    if num2 == 0:
        return "Error: Division by zero is not allowed"
    return num1 / num2

def main():
    print("=" * 40)
    print("   Smart Calculator v1.0")
    print("   Author: Mohd Hayat")
    print("   GitHub: hayat-ai-eng")
    print("=" * 40)
    
    try:
        # Professional user input
        first_number = float(input("Enter first number: "))
        second_number = float(input("Enter second number: "))
        
        print("\n" + "-" * 40)
        print("Results:")
        print("-" * 40)
        print(f"Addition:       {first_number} + {second_number} = {add(first_number, second_number)}")
        print(f"Subtraction:    {first_number} - {second_number} = {subtract(first_number, second_number)}")
        print(f"Multiplication: {first_number} * {second_number} = {multiply(first_number, second_number)}")
        print(f"Division:       {first_number} / {second_number} = {divide(first_number, second_number)}")
        print("-" * 40)
        
    except ValueError:
        print("Error: Please enter valid numbers only")

if __name__ == "__main__":
    main()