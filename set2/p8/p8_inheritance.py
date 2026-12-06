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