def addition(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b != 0:
        return a / b
    else:
        print("Error: Division by zero")
        return a 

def expp(a, b):
    return a ** b

def enterNumber():
    try:
        result = float(input("Enter first number: "))
        
        while True:
            print(f"\nCurrent result: {result}")
            print("""
Choose an operation:
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exponentiation
6. Exit
            """)
            choice = int(input("Enter your choice (1-6): "))
            
            if choice == 6:
                print("Goodbye!")
                break

            next_number = float(input("Enter the next number: "))

            match choice:
                case 1:
                    result = addition(result, next_number)
                case 2:
                    result = sub(result, next_number)
                case 3:
                    result = mul(result, next_number)
                case 4:
                    result = div(result, next_number)
                case 5:
                    result = expp(result, next_number)
                case _:
                    print("Invalid choice.")
    except ValueError:
        print("Please Enter a Valid Input.")

enterNumber()

