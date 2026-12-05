# Name: Ian Gabriel S. Derilo
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 5, 2026

def menu_options():
    print("\n========== STUDENT INFORMATION FILE SYSTEM ==========")
    print("1. Add a student")
    print("2. Display all students")
    print("3. Search a student by id")
    print("4. Update a student")
    print("0. Exit")


# main program
def main():
    while True:
        menu_options()
        choice = input("choose an option from 0 to 4: ").strip()
        if choice == "1":
            print("add a student - coming soon")
        elif choice == "2":
            print("display all students - coming soon")
        elif choice == "3":
            print("search a student - coming soon")
        elif choice == "4":
            print("update a student - coming soon")
        elif choice == "0":
            print("closing file system.... byeeee!")
            break
        else:
            print("invalid input, please type 0, 1, 2, 3, or 4")

main()