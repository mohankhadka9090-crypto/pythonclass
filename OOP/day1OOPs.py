
# Objecgt Oriented Programming in python(OOPs)

class Dog:
    
    # attributes
    species = "Germen Shepard"

    ## constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Hello from constructor")

    def Barks(self):
        print("Dog barks")
    
    def Eat(self):
        print("Dog eat meat")

dog1 = Dog("tommy", 10)
print(dog1.species)
dog1.Barks()
dog1.Eat()

print(dog1.name, dog1.age)





### Task 1 
## Create a class fo BankAccount with accon, name, balance, deposit(), withdraw() and create an objecct for this class
class BankAccount:

    def __init__(self, account, name, balance):
        self.account = account
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: Rs.{amount}")
        print(f"New Balance: Rs.{self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: Rs.{amount}")
            print(f"Remaining Balance: Rs.{self.balance}")
        else:
            print("Insufficient Balance!")


# Creating an object
acc1 = BankAccount("ACC101", "Mohan Khadka", 10000)

# Accessing attributes
print("Account Number:", acc1.account)
print("Account Holder:", acc1.name)
print("Balance:", acc1.balance)

# Using methods
acc1.deposit(5000)
acc1.withdraw(3000)





class Employee:
    def _init_(self, name, salary):
        self.name = name
        self.salary = salary
        
class Manager(Employee):
    def _init_(self, name, salary, department):
        super()._init_(name, salary)
        self.department = department
    
    def Display(self):
        print("Name: ", self.name)
        print("Salary: ", self.salary)
        print("Department:", self.department)
        
class Developer(Employee):
    def _init_(self, name, salary, role):
        super()._init_(name, salary)
        self.role = role
    
    def Display(self):
        print("Name: ", self.name)
        print("Salary: ", self.salary)
        print("Role: ", self.role)
        
m1 = Manager("Dipesh", 40000, "IT")
m2 = Manager("Mohan", 50000, "HR")

d1 = Developer("Bikash", 60000, "Backend")
d2 = Developer("Ankit", 55000, "Fullstack")

m1.Display()
print()
m2.Display()
print()


d1.Display()
print()
d2.Display()
print()