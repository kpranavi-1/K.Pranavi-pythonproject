import math

history = []

class NegativeSqrtError(Exception):
    pass

def calculator():
    while True:
        print("\n----- SCIENTIFIC CALCULATOR -----")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Show History")
        print("11. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 11:
                print("Calculator Closed.")
                break

            elif choice == 10:
                print("\nCalculation History:")
                for item in history:
                    print(item)
                continue

            if choice in [1, 2, 3, 4, 5]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = a + b
                elif choice == 2:
                    result = a - b
                elif choice == 3:
                    result = a * b
                elif choice == 4:
                    result = a / b
                else:
                    result = math.pow(a, b)

            elif choice == 6:
                a = float(input("Enter number: "))
                if a < 0:
                    raise NegativeSqrtError("Negative number not allowed")
                result = math.sqrt(a)

            elif choice == 7:
                a = float(input("Enter number: "))
                result = math.log(a)

            elif choice == 8:
                a = float(input("Enter angle in degrees: "))
                result = math.sin(math.radians(a))

            elif choice == 9:
                a = float(input("Enter angle in degrees: "))
                result = math.cos(math.radians(a))

            else:
                print("Invalid Choice!")
                continue

            print("Result:", result)
            history.append(result)

        except ValueError:
            print("Error: Please enter a valid number.")

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

        except OverflowError:
            print("Error: Result is too large.")

        except NegativeSqrtError as e:
            print("Error:", e)

        except Exception as e:
            print("Error:", e)

        else:
            print("Calculation completed successfully.")

        finally:
            print("Audit Status: Operation checked.")

calculator()