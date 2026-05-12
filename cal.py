def calculator():
    print("=== WELCOME TO THE CALCULATOR APP ===")
    print("Supports: addition(+), subtraction(-), multiplication(*), division(/)")
    print("Type 'exit' to quit.\n")

    while True:

        expression = input("Enter expression: ")

        if expression == "exit":
            print("Exit the calculator")
            break

        try:
            allowed = "0123456789+-*/%.() "

            if all(char in allowed for char in expression):

                result = eval(expression)
                print("Result:", result)

            else:
                print("Error: Invalid expression")

        except ZeroDivisionError:
            print("Error: Division by zero")

        except Exception as e:
            print("Error: Invalid expression")


calculator()