# Name: Ian Gabriel S. Derilo
# Section: IV-BSIT-B
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026

# classes starts here
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_info(self):
        print(f"{self.code} - {self.title}")


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print(f"\n!!!!! {new_grade} is not a valid grade for {self.name}, it must be from 0 to 100. !!!!!")
        return False

    def display_info(self):
        print(f"{self.student_id} | {self.name} | grade: {self.__grade:.2f}")

    def update_info(self, new_name=None, new_grade=None):
        if new_name is not None:
            self.name = new_name
        if new_grade is not None:
            self.set_grade(new_grade)

class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\n=============== SECTION {self.name} ===============")
        self.subject.display_info()
        for student in self.students:
            student.display_info()
        print(f"total students: {len(self.students)}")

    def class_average(self):
        total = 0
        for student in self.students:
            total += student.get_grade()
        return total / len(self.students)
# classes ends here

# main program
def main():

    subject = Subject("ELEc 4", "Elective Subject")
    section = Section("IV-BSIT-B", subject)

    student1 = Student("2024-001", "Lorde", 91)
    student2 = Student("2024-002", "Fonzi", 89)
    student3 = Student("2024-003", "Ethel Cain", 88)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    section.list_students()

    print("\nupdating Fonzi...")
    student2.update_info(new_name="Fonzi", new_grade=90)

    print("\ntrying an invalid grade for Fonzi...")
    student1.set_grade(150)

    try:
        print(student1.__grade)
    except AttributeError:
        print("\nthe grade is private, it can only be read with get_grade().")

    print("\nonce updated:")
    section.list_students()
    print(f"class average: {section.class_average():.2f}")

main()