# List - remove duplicate elements
"""numbers = [10,20,10,30,20,40,50]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)

print("1.unique element:",unique)"""

# list - find second largest number
"""numbers = [10,50,30,80,60,80]
largest = numbers[0]
second_largest = None

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num < largest:
        if second_largest is None or num :
          second_largest
        second_largest = num
print("2.second largest:",second_largest)"""

# set - common elements 
"""set1 = {10,20,30,40,50}
set2 = {30,40,50,60,70}

common = set1.intersection(set2)
print("3.common elements:",common)"""

# set - unique elements
"""set1 = {1,2,3,4,5}
set2 = {3,4,5,6,7}

unique = set1.difference(set2)

print("4.unique elements:",unique)"""

# Tuple - maximum and minimum
"""numbers = (45,12,78,23,90,5)

maximum = numbers[0]
minimum = numbers[0]

for num in numbers:
    if num > maximum:
        maximum = num

    if num < minimum:
        minimum = num

print("5.maximum:",maximum)
print("5.minimum:",minimum)"""

# dictinaory - student marks
"""students = {
    "Rahul": 75,
    "Amit": 45,
    "Sneha": 90,
    "Priya": 65,
    "Rohit": 55
}

for name, marks in students.items():
    print(name, marks)

print("Highest Marks:", max(students.values()))

print("Average Marks:", sum(students.values()) / len(students))

for name, marks in students.items():
    if marks > 60:
        print(name, marks)"""

# dictionary - character frequency
"""text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(frequency)"""

# class & object - employee management
"""class Employee:

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)
        print("-------------------")


e1 = Employee(101, "Rahul", "IT", 30000)
e2 = Employee(102, "Sneha", "HR", 35000)
e3 = Employee(103, "Amit", "Finance", 40000)

e1.display_details()
e2.display_details()
e3.display_details()"""

# oop bank account
"""class BankAccount:

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount Deposited:", amount)
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance")
        elif amount > 0:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Invalid Amount")

    def check_balance(self):
        print("Current Balance:", self.balance)


a1 = BankAccount(101, "Rahul", 5000)
a2 = BankAccount(102, "Sneha", 10000)

a1.deposit(2000)
a1.withdraw(1000)
a1.check_balance()

print("----------------")

a2.deposit(3000)
a2.withdraw(15000)
a2.check_balance()"""

class Library:
    books = []

    def __init__(self, bid, name, author):
        self.bid = bid
        self.name = name
        self.author = author
        self.status = "Available"

    def add_book(self):
        Library.books.append(self)

    def display_books(self):
        for b in Library.books:
            print(b.bid, b.name, b.author, b.status)

    def issue_book(self, bid):
        for b in Library.books:
            if b.bid == bid:
                if b.status == "Available":
                    b.status = "Issued"
                    print("Book Issued")
                else:
                    print("Already Issued")

    def return_book(self, bid):
        for b in Library.books:
            if b.bid == bid:
                if b.status == "Issued":
                    b.status = "Available"
                    print("Book Returned")
                else:
                    print("Already Available")


b1 = Library(101, "Python", "Guido")
b2 = Library(102, "Java", "James")
b3 = Library(103, "SQL", "Codd")

b1.add_book()
b2.add_book()
b3.add_book()

b1.display_books()
b1.issue_book(101)
b1.return_book(101)
b1.display_books()