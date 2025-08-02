def main():
    print("Integer/Float Calculater") 
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the secod number: "))
        operation = input("Enter the operation (+, -, *, /): ").strip()

        if operation =='+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
             if num2 == 0:
                 print("Error: No division by zero!")
                 return
             result = num1 / num2
        else:
            print("Invalid Operation")
            return
        
        if result == int(result):
            print(f"Result: {int(result)}")
        else:
         print(f"Result: {result: .2f}")

    except ValueError:
        print("Error: Please enter valid number")

if __name__ == "__main__":
    main()
