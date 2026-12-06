# Name: Ian Gabriel S. Derilo
# Section: IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026

# user input functions starts here
def ask_whole_number(question, minimum, maximum):
    while True:
        try:
            number = int(input(question))
        except ValueError:
            print("\n!!!!! invalid input, please type a whole number. !!!!!")
            continue

        if minimum <= number <= maximum:
            return number
        print(f"\n!!!!! the number must be from {minimum} to {maximum}. !!!!!")


def ask_list_of_numbers(question):
    while True:
        text = input(question).split()
        if len(text) == 0:
            print("\n!!!!! please type at least one number. !!!!!")
            continue

        try:
            return [int(item) for item in text]
        except ValueError:
            print("\n!!!!! invalid input, please type whole numbers only. !!!!!")
# user input functions ends here

# recursive functions starts here

# factorial
# base case: when n is 1 or less, the answer is 1
# recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# sum_numbers
# base case: when n is 0 or less, the sum is 0
# recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)

# fibonacci (the sequence is 0, 1, 1, 2, 3, 5, ...)
# base case: the 1st number is 0 and the 2nd number is 1
# recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# fibonacci_terms (gives the first n terms as a list, so the program can display them)
# base case: when n is 0, the list is empty
# recursive call: fibonacci_terms(n - 1) plus the nth number
def fibonacci_terms(n):
    if n == 0:
        return []
    return fibonacci_terms(n - 1) + [fibonacci(n)]

# search
# base case: an empty list means the target was not found (False), and a match with the first item means it was found (True)
# recursive call: search(items[1:], target) looks at the rest of the list
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)

# recursive functions ends here

def menu_options():
    print("\n========== RECURSION TOOLKIT ==========")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of numbers from 1 to n")
    print("4. Search a number in a list")
    print("0. Exit")

# main program
def main():
    while True:
        menu_options()
        choice = input("choose an option from 0 to 4: ").strip()
        if choice == "1":
            n = ask_whole_number("\nenter a number from 0 to 500: ", 0, 500)
            print(f"\n{n}! = {factorial(n)}")
        elif choice == "2":
            n = ask_whole_number("\nhow many fibonacci terms (1 to 25)? ", 1, 25)
            print(f"\nthe fibonacci number at position {n} is {fibonacci(n)}")
            print(f"the first {n} terms are: {fibonacci_terms(n)}")
        elif choice == "3":
            n = ask_whole_number("\nenter a number from 1 to 500: ", 1, 500)
            print(f"\nthe sum of 1 to {n} is {sum_numbers(n)}")
        elif choice == "4":
            items = ask_list_of_numbers("\nenter whole numbers separated by spaces: ")
            target = ask_whole_number("enter the number to search: ", -1000000, 1000000)
            if search(items, target):
                print(f"\n{target} is in the list {items}")
            else:
                print(f"\n{target} is not in the list {items}")
        elif choice == "0":
            print("closing recursion toolkit.... byeeee!")
            break
        else:
            print("invalid input, please type 0, 1, 2, 3, or 4")

main()