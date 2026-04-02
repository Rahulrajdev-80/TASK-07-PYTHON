from abc import ABC, abstractmethod
from functools import reduce

#  Task 2: Abstraction

class AbstractUser(ABC):
    @abstractmethod
    def get_details(self):
        pass

# Parent Class

class User(AbstractUser):
    def __init__(self, name, id):
        self.name = name
        self.id = id

#  Task 1: super() usage

class Student(User):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)
        self.dept = dept
        self.fees = int(fees)

    def get_details(self):
        return f"Student: {self.name}, {self.id}, {self.dept}, {self.fees}"

class Faculty(User):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = int(salary)

    def get_details(self):
        return f"Faculty: {self.name}, {self.id}, Salary: {self.salary}"

class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id, salary)
        self.duration = duration

    def get_details(self):
        return f"TempFaculty: {self.name}, {self.id}, Salary: {self.salary}, Duration: {self.duration}"

# Data

students = [
    Student("Ravi", 101, "IT", 50000),
    Student("Arun", 102, "CSE", 40000),
    Student("Kiran", 103, "ECE", 60000)
]

faculty = [
    Faculty("Meena", 201, 40000),
    Faculty("John", 202, 35000),
    TempFaculty("David", 203, 30000, "6 months")
]

# Final Challenge: Print all details

print("---- All Details ----")
for s in students:
    print(s.get_details())

for f in faculty:
    print(f.get_details())

#  Task 3: Sorting using key

students.sort(key=lambda x: x.fees)
faculty.sort(key=lambda x: x.salary)

print("\n---- Sorted Students (by fees) ----")
for s in students:
    print(s.get_details())

print("\n---- Sorted Faculty (by salary) ----")
for f in faculty:
    print(f.get_details())

#  Task 4: map()

names = list(map(lambda s: s.name, students))
print("\nStudent Names:", names)

#  Task 5: filter()

high_fee_students = list(filter(lambda s: s.fees > 50000, students))
high_salary_faculty = list(filter(lambda f: f.salary > 30000, faculty))

print("\nHigh Fee Students:")
for s in high_fee_students:
    print(s.get_details())

print("\nHigh Salary Faculty:")
for f in high_salary_faculty:
    print(f.get_details())

#  Task 6: reduce()

total_fees = reduce(lambda acc, s: acc + s.fees, students, 0)
total_salary = reduce(lambda acc, f: acc + f.salary, faculty, 0)

print("\nTotal Fees:", total_fees)
print("Total Salary:", total_salary)

#  Task 7: Higher Order Function

def process_users(users, func):
    return list(map(func, users))

processed = process_users(students, lambda s: s.name.upper())
print("\nProcessed Names:", processed)