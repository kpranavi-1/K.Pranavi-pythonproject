# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Recursive Factorial
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)


# Recursive List Sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


# Default and keyword arguments
def greet(name, message="Welcome"):
    print(message, name)


# Global variable
count = 0

def operation():
    global count
    count += 1
    print("Total operations:", count)


# Main program
while True:
    print("\n----- FUNCTIONAL DATA PIPELINE -----")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Sum of List")
    print("4. Lambda, Filter and Map")
    print("5. Default and Keyword Arguments")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()
        operation()

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))
        operation()

    elif choice == 3:
        numbers = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(numbers))
        operation()

    elif choice == 4:
        numbers = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, numbers))
        even = list(filter(lambda x: x % 2 == 0, clean))
        squared = list(map(lambda x: x ** 2, even))

        print("Original List:", numbers)
        print("Cleaned List:", clean)
        print("Even Numbers:", even)
        print("Squared Values:", squared)
        operation()

    elif choice == 5:
        name = input("Enter name: ")
        greet(name)
        greet(message="Hello", name=name)
        operation()

    elif choice == 6:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")