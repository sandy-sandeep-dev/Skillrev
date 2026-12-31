def fibonacci(number):

    if number == 0:
        return 0

    if number == 1:
        return 1

    return fibonacci(number - 1) + fibonacci(number - 2)

terms = int(input("Enter the number of terms: "))
if terms <= 0:
    print("Please enter a positive number of terms.")
else:
    print("Fibonacci Sequence:")

    for index in range(terms):
        print(fibonacci(index), end=" ")