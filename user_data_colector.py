import re

class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def display(self):
        print("\nUser Information:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Email: {self.email}")


    def validate_email(email):
      pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
      return re.match(pattern, email)
    def data_saver(self):
        with open("user_data.txt", "w", encoding="utf-8") as f:
            f.write(f"{self.name}\n{self.age}\n{self.email}\n")
    def data_loader(self):
        try:
            with open("user_data.txt", "r", encoding="utf-8") as f:
                self.name = f.readline().strip()
                self.age = int(f.readline().strip())
                self.email = f.readline().strip()
        except FileNotFoundError:
            print("user_data.txt file not found. Please save data first.")

try:
    name = input("Enter name: ")

    age = int(input("Enter age: "))
    if age <= 0:
        raise ValueError("Age must be positive")

    email = input("Enter email: ")
    if not User.validate_email(email):
        raise ValueError("Invalid email format")

    user = User(name, age, email)
    user.data_saver()
    user.data_loader()
    user.display()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unknown error:", e)
