# class Student:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

#     def details(self):
#         return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"
        
# student1 = Student("Alice", 20, "A")
# student2 = Student("Bob", 22, "B")
# print(student1.details())
# print(student2.details())






# class Car:
#     def __init__(self, make, model):
#         self.make = make
#         self.model = model


#     def description(self):
#         return f"{self.make} {self.model} is driving"
    
# car1 = Car("Toyota", "Corolla")
# car2 = Car("Honda", "Civic")
# print(car1.description())
# print(car2.description())




class BankAccount:
    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited {amount}. New balance is {self.balance}."
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds."
        self.balance -= amount
        return f"Withdrew {amount}. New balance is {self.balance}."
    
    def account_details(self):
        return f"Account Number: {self.account_number}, Account Holder: {self.account_holder}, Balance: {self.balance}"


    
account1 = BankAccount("009056789", "Spectre", 10000000)
print(account1.account_details())
print(withdraw_amount := account1.withdraw(500000))
print(account1.account_details())

