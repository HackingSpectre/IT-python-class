import json
import os
from datetime import datetime

class CourseSystem:
    def __init__(self, data_file="data.json"):
        self.data_file = data_file
        self.data = self.load_data()
        self.current_user = None
    
    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {"students": [], "courses": [], "components": [], "transactions": [], "admin": {"username": "admin", "password": "admin123"}}
    
    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=4)
    
    def login(self):
        user_id = input("Enter your student ID: ")
        password = input("Enter your password: ")
        
        for student in self.data["students"]:
            if student["student_id"] == user_id and student["password"] == password:
                self.current_user = student
                return True
        
        print("Invalid credentials!")
        return False
    
    def register_student(self):
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        password = input("Create a password: ")
        
        student_id = f"S{len(self.data['students']) + 1:03d}"
        new_student = {
            "student_id": student_id,
            "name": name,
            "email": email,
            "password": password,
            "registered_courses": [],
            "purchased_components": [],
            "balance": 0.0
        }
        
        self.data["students"].append(new_student)
        self.save_data()
        print(f"Registration successful! Your student ID is: {student_id}")
    
    def show_courses(self):
        print("\nAvailable Courses:")
        for course in self.data["courses"]:
            print(f"{course['course_id']}: {course['name']} - ${course['fee']}")
    
    def show_components(self):
        print("\nAvailable Components:")
        for comp in self.data["components"]:
            print(f"{comp['component_id']}: {comp['name']} - ${comp['price']} ({comp['quantity']} available)")
    
    def register_course(self):
        self.show_courses()
        course_id = input("Enter course ID to register: ")
        
        course = next((c for c in self.data["courses"] if c["course_id"] == course_id), None)
        if not course:
            print("Invalid course ID!")
            return
        
        if course_id in self.current_user["registered_courses"]:
            print("You're already registered for this course!")
            return
        
        if self.current_user["balance"] < course["fee"]:
            print("Insufficient balance!")
            return
        
        self.current_user["balance"] -= course["fee"]
        self.current_user["registered_courses"].append(course_id)
        
        transaction = {
            "transaction_id": f"T{len(self.data['transactions']) + 1:05d}",
            "student_id": self.current_user["student_id"],
            "type": "course_registration",
            "item_id": course_id,
            "amount": course["fee"],
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.data["transactions"].append(transaction)
        
        self.save_data()
        print(f"Successfully registered for {course['name']}!")
    
    def purchase_component(self):
        self.show_components()
        comp_id = input("Enter component ID to purchase: ")
        quantity = int(input("Enter quantity: "))
        
        component = next((c for c in self.data["components"] if c["component_id"] == comp_id), None)
        if not component:
            print("Invalid component ID!")
            return
        
        if quantity > component["quantity"]:
            print("Not enough stock!")
            return
        
        total_cost = component["price"] * quantity
        if self.current_user["balance"] < total_cost:
            print("Insufficient balance!")
            return
        
        self.current_user["balance"] -= total_cost
        component["quantity"] -= quantity
        
        # Update purchased components
        purchased = next((p for p in self.current_user["purchased_components"] if p["component_id"] == comp_id), None)
        if purchased:
            purchased["quantity"] += quantity
        else:
            self.current_user["purchased_components"].append({
                "component_id": comp_id,
                "quantity": quantity
            })
        
        transaction = {
            "transaction_id": f"T{len(self.data['transactions']) + 1:05d}",
            "student_id": self.current_user["student_id"],
            "type": "component_purchase",
            "item_id": comp_id,
            "quantity": quantity,
            "amount": total_cost,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.data["transactions"].append(transaction)
        
        self.save_data()
        print(f"Purchased {quantity} of {component['name']}!")
    
    def add_funds(self):
        amount = float(input("Enter amount to add: $"))
        self.current_user["balance"] += amount
        
        transaction = {
            "transaction_id": f"T{len(self.data['transactions']) + 1:05d}",
            "student_id": self.current_user["student_id"],
            "type": "add_funds",
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.data["transactions"].append(transaction)
        
        self.save_data()
        print(f"Added ${amount}. New balance: ${self.current_user['balance']}")
    
    def show_profile(self):
        print(f"\nStudent Profile:")
        print(f"ID: {self.current_user['student_id']}")
        print(f"Name: {self.current_user['name']}")
        print(f"Email: {self.current_user['email']}")
        print(f"Balance: ${self.current_user['balance']}")
        
        print("\nRegistered Courses:")
        for course_id in self.current_user["registered_courses"]:
            course = next((c for c in self.data["courses"] if c["course_id"] == course_id), None)
            if course:
                print(f"- {course['name']}")
        
        print("\nPurchased Components:")
        for item in self.current_user["purchased_components"]:
            comp = next((c for c in self.data["components"] if c["component_id"] == item["component_id"]), None)
            if comp:
                print(f"- {comp['name']} (Qty: {item['quantity']})")
    
    def run(self):
        while True:
            if not self.current_user:
                print("\n1. Login")
                print("2. Register")
                print("3. Exit")
                choice = input("Select option: ")
                
                if choice == "1":
                    if self.login():
                        print(f"Welcome, {self.current_user['name']}!")
                elif choice == "2":
                    self.register_student()
                elif choice == "3":
                    break
                else:
                    print("Invalid option!")
            else:
                print("\n1. View Courses")
                print("2. View Components")
                print("3. Register for Course")
                print("4. Purchase Component")
                print("5. Add Funds")
                print("6. View Profile")
                print("7. Logout")
                
                choice = input("Select option: ")
                
                if choice == "1":
                    self.show_courses()
                elif choice == "2":
                    self.show_components()
                elif choice == "3":
                    self.register_course()
                elif choice == "4":
                    self.purchase_component()
                elif choice == "5":
                    self.add_funds()
                elif choice == "6":
                    self.show_profile()
                elif choice == "7":
                    self.current_user = None
                    print("Logged out successfully!")
                else:
                    print("Invalid option!")

if __name__ == "__main__":
    system = CourseSystem()
    system.run()