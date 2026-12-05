# Name: Ian Gabriel S. Derilo
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 5, 2026

import os

import os

file_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")

# file functions starts here
def load_students(): # read the saved records in the file
    students = []

    try:
        with open(file_name, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue

                parts = line.split("|")
                if len(parts) != 4:
                    continue

                try:
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "section": parts[2],
                        "average": float(parts[3]),
                    })
                except ValueError:
                    continue
    except FileNotFoundError:
        print("\nno students.txt yet, starting with an empty list.")

    return students


def save_students(students): # this willl write all the records to the file
    try:
        with open(file_name, "w") as file:
            for student in students:
                file.write(f"{student['id']}|{student['name']}|{student['section']}|{student['average']}\n")
    except OSError:
        print("\n!!!!! the records could not be saved. !!!!!")
# file functions ends here


def show_student(student): # print 1 student
    print(f"id      : {student['id']}")
    print(f"name    : {student['name']}")
    print(f"section : {student['section']}")
    print(f"average : {student['average']:.2f}")


def display_students(students):
    if not students:
        print("\nno students yet.")
        return

    print("\n=============== STUDENT RECORDS ================")
    for number, student in enumerate(students, start=1):
        print(f"\nstudent {number}")
        show_student(student)
    print(f"\ntotal students: {len(students)}")
    print("================================================")

def menu_options():
    print("\n========== STUDENT INFORMATION FILE SYSTEM ==========")
    print("1. Add a student")
    print("2. Display all students")
    print("3. Search a student by id")
    print("4. Update a student")
    print("0. Exit")


# main program
def main():
    students = load_students()
    while True:
        menu_options()
        choice = input("choose an option from 0 to 4: ").strip()
        if choice == "1":
            print("add a student - coming soon")
        elif choice == "2":
            display_students(students)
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