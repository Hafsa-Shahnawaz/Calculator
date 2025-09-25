def calculator():
    print("=== Simple Calculator ===")
    print("Operations: +, -, *, /, ** (power)")
    
    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            
            operation = input("Enter operation (+, -, *, /, **): ")
            
            num2 = float(input("Enter second number: "))
            
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Error: Cannot divide by zero!")
                    continue
                result = num1 / num2
            elif operation == '**':
                result = num1 ** num2
            else:
                print("Invalid operation!")
                continue
            
            print(f"\nResult: {num1} {operation} {num2} = {result}")
            
            again = input("\nDo another calculation? (y/n): ").lower()
            if again != 'y':
                print("Thanks for using the calculator!")
                break
                
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    calculator()