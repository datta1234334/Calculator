def calculator():
    print("=== SIMPLE CALCULATOR ===")
    print("Operations: + (add), - (subtract), * (multiply), / (divide), ** (power)")
    
    while True:
        try:
            # Get input numbers
            num1 = float(input("\nEnter first number: "))
            op = input("Enter operation (+, -, *, /, **): ")
            num2 = float(input("Enter second number: "))
            
            # Perform calculation
            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                if num2 == 0:
                    print("Error: Cannot divide by zero!")
                    continue
                result = num1 / num2
            elif op == '**':
                result = num1 ** num2
            else:
                print("Invalid operation! Use +, -, *, /, or **")
                continue
            
            # Display result
            print(f"{num1} {op} {num2} = {result}")
            
            # Ask to continue
            again = input("Calculate again? (y/n): ").lower()
            if again != 'y':
                print("Thanks for using the calculator!")
                break
                
        except ValueError:
            print("Please enter valid numbers!")
        except Exception as e:
            print(f"Error: {e}")

# Run the calculator
if __name__ == "__main__":
    calculator()