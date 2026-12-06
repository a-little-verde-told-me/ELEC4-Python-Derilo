# Name: Ian Gabriel S. Derilo
# Section: IV-BSIT-B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026

# classes starts here
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"hello, i am {self.name} and i am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, course, year_level):
        super().__init__(name, age)
        self.course = course
        self.year_level = year_level

    def introduce(self):
        super().introduce()
        print(f"i am a year {self.year_level} {self.course} student.")

class Teacher(Person):
    def __init__(self, name, age, subject, years_teaching):
        super().__init__(name, age)
        self.subject = subject
        self.years_teaching = years_teaching

    def introduce(self):
        print(f"good day, i am Professor {self.name}.")
        print(f"i teach {self.subject} and i have been teaching for {self.years_teaching} years.\n")
# classes ends here


# main program
def main():

    people = [
        Person("Ethel Cain", 30),
        Student("Ian Gabriel S. Derilo", 21, "BSIT", 4),
        Teacher("Carl Gustaf Patrick Ferrer", 35, "Python Programming", 8),
    ]

    for person in people:
        print()
        person.introduce()

main()


# INHERITANCE VS POLYMORPHISM
# Inheritance means a child class takes on the attributes and methods of a parent class.
# In my code, Student and Teacher inherit from Person, getting name, age, and introduce(),
# while using super().__init__() to set them up. Polymorphism means using the exact same
# method name can give different results depending on the object. I stored a Person,
# Student, and Teacher in a single list and called introduce() on each, and every object
# printed its own version since the child classes override introduce().