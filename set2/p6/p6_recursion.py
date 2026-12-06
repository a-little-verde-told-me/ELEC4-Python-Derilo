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
            print("factorial: ")
        elif choice == "2":
            print("fibonacci: ")
        elif choice == "3":
            print("sum of numbers: ")
        elif choice == "4":
            print("search: ")
        elif choice == "0":
            print("closing recursion toolkit.... byeeee!")
            break
        else:
            print("invalid input, please type 0, 1, 2, 3, or 4")

main()