# Q.1 Create a class to represent a bank account. Include attributes like account number,balance,and methods like deposit,withdraw and check balance.

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance\

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")




acc1 = BankAccount("1234567890", 1000)
acc1.deposit(500)
acc1.withdraw(300)
acc1.check_balance()




# Q.2 Develop a library class that has instance variables book_name,author,availability status. the class should provide methods to check out a book, return a book and display available books.

class Library:
    def __init__(self, book_name, author, available=True):
        self.book_name = book_name
        self.author = author
        self.available = available


    def checkout(self):
        if self.available:
            self.available = False
            print(f'"{self.book_name}" by {self.author} has been checked out.')
        else:
            print(f'"{self.book_name}" is currently not available.')

   
    def return_book(self):
        if not self.available:
            self.available = True
            print(f'"{self.book_name}" has been returned.')
        else:
            print(f'"{self.book_name}" is already available in the library.')

   
    def display_status(self):
        status = "Available" if self.available else "Not Available"
        print(f'Book: {self.book_name}, Author: {self.author}, Status: {status}')



book1 = Library("Harry Potter", "J.K. Rowling")
book2 = Library("The Alchemist", "Paulo Coelho", False)


book1.display_status()
book2.display_status()


book1.checkout()
book1.checkout()

book2.return_book()

book1.display_status()
book2.display_status()

# Q.3 Create a python program to show how manager class inherits attributes and methods from both Person and Employee, and how we can add additional behaviours and properties in the Manager class.Person class :contains common attributes like name and age.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print(f"Name: {self.name}, Age: {self.age}")



class Employee:
    def __init__(self, emp_id, salary):
        self.emp_id = emp_id
        self.salary = salary

    def display_employee(self):
        print(f"Employee ID: {self.emp_id}, Salary: ₹{self.salary}")



class Manager(Person, Employee):
    def __init__(self, name, age, emp_id, salary, department):
        Person.__init__(self, name, age)
        Employee.__init__(self, emp_id, salary)
        self.department = department

    def display_manager(self):
        self.display_person()
        self.display_employee()
        print(f"Department: {self.department}")

    def manage_team(self):
        print(f"{self.name} is managing the {self.department} team.")


m1 = Manager("ALISHA", 20, "EMP101", 50000, "IT")

m1.display_manager()
m1.manage_team()

# Q.4 Create a base class Vehicle with a method move() and two sub classes car and bicycle. Override the move method in both the subclasses.
#The car should print "Driving on the road" and the bicycle should print "Pedalin gon the road".
#Demonstrate polymorphism by calling the move method()

class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("Driving on the road")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling on the road")

vehicles = [Car(), Bicycle()]
for v in vehicles:
    v.move()
  
