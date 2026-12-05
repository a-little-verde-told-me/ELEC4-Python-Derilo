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

def search_student(students):
    student_id = ask_text("\nenter the student id to search: ")
    student = find_student(students, student_id)

    if student is None:
        print(f"\n!!!!! no student found with the id {student_id}. !!!!!")
        return

    print("\nstudent found:")
    show_student(student)

# user input functions starts here
def ask_text(question):
    while True:
        text = input(question).strip()
        if text == "":
            print("\n!!!!! this cannot be empty. !!!!!")
        elif "|" in text:
            print("\n!!!!! please do not use the | symbol. !!!!!")
        else:
            return text


def ask_average(question):
    while True:
        try:
            average = float(input(question))
        except ValueError:
            print("\n!!!!! invalid input, please type a number. !!!!!")
            continue

        if 0 <= average <= 100:
            return average
        print("\n!!!!! the average must be between 0 and 100. !!!!!")
# user input functions ends here


def find_student(students, student_id):
    for student in students:
        if student["id"].lower() == student_id.lower():
            return student
    return None


def add_student(students):
    student_id = ask_text("\nenter the student id: ")

    if find_student(students, student_id):
        print(f"\n!!!!! the id {student_id} already exists. !!!!!")
        return

    name = ask_text("enter the full name: ")
    section = ask_text("enter the course/section: ")
    average = ask_average("enter the general average: ")

    students.append({"id": student_id, "name": name, "section": section, "average": average})
    save_students(students)
    print(f"\n{name} was added and saved.")

def update_student(students):
    student_id = ask_text("\nenter the student id to update: ")
    student = find_student(students, student_id)

    if student is None:
        print(f"\n!!!!! no student found with the id {student_id}. !!!!!")
        return

    print("\ncurrent information:")
    show_student(student)

    print("\nenter the new information:")
    student["name"] = ask_text("enter the full name: ")
    student["section"] = ask_text("enter the course/section: ")
    student["average"] = ask_average("enter the general average: ")

    save_students(students)
    print("\nthe student was updated and saved.")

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
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "0":
            print("closing file system.... byeeee!")
            break
        else:
            print("invalid input, please type 0, 1, 2, 3, or 4")

main()