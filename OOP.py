# Object-Oriented Programming (OOP) - Complete Beginner Guide
# OOP is a way to organize code by grouping related data and functions together

# ============================================================================
# 1. CLASSES AND OBJECTS - The Foundation
# ============================================================================

# A CLASS is like a blueprint or template
# An OBJECT is an actual thing created from that blueprint

class Dog:
    """This is a class - a blueprint for creating dog objects"""

    # The __init__ method runs automatically when you create a new object
    # 'self' refers to the specific object being created
    def __init__(self, name, age, breed):
        # These are ATTRIBUTES - data/properties that belong to each dog
        self.name = name
        self.age = age
        self.breed = breed

    # These are METHODS - functions that belong to the class
    def bark(self):
        """Dog can bark"""
        print(f"{self.name} says: Woof! Woof!")

    def get_info(self):
        """Returns information about the dog"""
        return f"{self.name} is a {self.age} year old {self.breed}"


# Creating objects (instances) from the Dog class
dog1 = Dog("Buddy", 3, "Golden Retriever")
dog2 = Dog("Max", 5, "German Shepherd")
dog3 = Dog("Bella", 2, "Labrador")

print("--- Creating Objects ---")
print(dog1.get_info())  # Access attributes
print(dog2.get_info())
dog1.bark()  # Call methods
dog2.bark()


# ============================================================================
# 2. THE FOUR PILLARS OF OOP
# ============================================================================

# A. ENCAPSULATION - Bundling data and methods together
# ============================================================================

class BankAccount:
    """Example of encapsulation - keeping related data together"""

    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance  # _ means "use carefully, this is private"

    def deposit(self, amount):
        """Add money to account"""
        if amount > 0:
            self._balance += amount
            print(f"Deposited ${amount}. New balance: ${self._balance}")
        else:
            print("Deposit amount must be positive!")

    def withdraw(self, amount):
        """Remove money from account"""
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self._balance}")
        else:
            print("Invalid withdrawal amount!")

    def get_balance(self):
        """Check balance"""
        return self._balance


print("\n--- Encapsulation Example ---")
account = BankAccount("John", 1000)
account.deposit(500)
account.withdraw(200)
print(f"Final balance: ${account.get_balance()}")


# B. ABSTRACTION - Hiding complexity, showing only what's needed
# ============================================================================

class Car:
    """Abstraction: Users don't need to know HOW the engine works"""

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self._is_running = False

    def start(self):
        """Simple interface to start the car"""
        # Behind the scenes, lots of complex things happen
        # But the user just calls start()
        self._is_running = True
        print(f"{self.brand} {self.model} is now running!")

    def stop(self):
        """Simple interface to stop the car"""
        self._is_running = False
        print(f"{self.brand} {self.model} stopped.")

    def drive(self):
        """Drive the car"""
        if self._is_running:
            print(f"Driving the {self.brand} {self.model}...")
        else:
            print("Start the car first!")


print("\n--- Abstraction Example ---")
my_car = Car("Toyota", "Camry")
my_car.drive()      # Can't drive yet
my_car.start()      # Start it
my_car.drive()      # Now we can drive
my_car.stop()


# C. INHERITANCE - Classes sharing code
# ============================================================================

# Parent class (base class)
class Animal:
    """Parent class - shared by all animals"""

    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def make_sound(self):
        print(f"{self.name} says: {self.sound}")

    def eat(self):
        print(f"{self.name} is eating...")


# Child classes (inherit from Animal)
class Cat(Animal):
    """Inherits from Animal, adds cat-specific behavior"""

    def __init__(self, name, sound, indoor=True):
        super().__init__(name, sound)  # Call parent's __init__
        self.indoor = indoor

    def scratch(self):
        print(f"{self.name} is scratching the furniture!")


class Bird(Animal):
    """Inherits from Animal, adds bird-specific behavior"""

    def __init__(self, name, sound, can_fly=True):
        super().__init__(name, sound)
        self.can_fly = can_fly

    def fly(self):
        if self.can_fly:
            print(f"{self.name} is flying!")
        else:
            print(f"{self.name} cannot fly.")


print("\n--- Inheritance Example ---")
cat = Cat("Whiskers", "Meow")
cat.make_sound()    # Inherited method
cat.eat()           # Inherited method
cat.scratch()       # Cat-specific method

bird = Bird("Tweety", "Chirp")
bird.make_sound()
bird.fly()


# D. POLYMORPHISM - Different classes, same method name, different behavior
# ============================================================================

class Shape:
    """Parent class for shapes"""

    def area(self):
        """This will be overridden by child classes"""
        pass


class Rectangle(Shape):
    """Rectangle shape"""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Calculate rectangle area"""
        return self.width * self.height


class Circle(Shape):
    """Circle shape"""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Calculate circle area"""
        return 3.14159 * (self.radius ** 2)


class Triangle(Shape):
    """Triangle shape"""

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        """Calculate triangle area"""
        return (self.base * self.height) / 2


print("\n--- Polymorphism Example ---")
shapes = [
    Rectangle(5, 10),
    Circle(7),
    Triangle(6, 8)
]

# Same method name (area), different behavior for each shape!
for shape in shapes:
    print(f"Area: {shape.area()}")


# ============================================================================
# 3. MAGIC METHODS (Dunder Methods) - Special behavior
# ============================================================================

class Person:
    """Demonstrates magic/dunder methods"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        """What you see when you print() the object"""
        return f"{self.name} ({self.age} years old)"

    def __repr__(self):
        """Technical representation"""
        return f"Person('{self.name}', {self.age})"

    def __eq__(self, other):
        """Check if two people are equal"""
        return self.name == other.name and self.age == other.age

    def __lt__(self, other):
        """Less than - for sorting"""
        return self.age < other.age

    def __add__(self, years):
        """Add years to person's age"""
        return Person(self.name, self.age + years)

    def __len__(self):
        """Length - returns name length"""
        return len(self.name)


print("\n--- Magic Methods Example ---")
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)
person3 = Person("Alice", 25)

print(person1)              # Uses __str__
print(repr(person1))        # Uses __repr__
print(person1 == person3)   # Uses __eq__ (True)
print(person1 < person2)    # Uses __lt__ (True)
print(len(person1))         # Uses __len__

older_alice = person1 + 5   # Uses __add__
print(older_alice)


# ============================================================================
# 4. CLASS VARIABLES vs INSTANCE VARIABLES
# ============================================================================

class Student:
    """Demonstrates class vs instance variables"""

    school_name = "Greenfield High"  # CLASS VARIABLE - shared by all students
    total_students = 0               # CLASS VARIABLE - count all students

    def __init__(self, name, grade):
        self.name = name             # INSTANCE VARIABLE - unique to each student
        self.grade = grade           # INSTANCE VARIABLE - unique to each student
        Student.total_students += 1  # Increment class variable

    @classmethod
    def get_school_name(cls):
        """Access class variables"""
        return cls.school_name

    @classmethod
    def get_total_students(cls):
        """Get count of all students"""
        return cls.total_students


print("\n--- Class vs Instance Variables ---")
student1 = Student("Emma", 10)
student2 = Student("Liam", 11)
student3 = Student("Olivia", 10)

print(f"School: {Student.get_school_name()}")
print(f"Total students: {Student.get_total_students()}")
print(f"Student 1: {student1.name}, Grade: {student1.grade}")


# ============================================================================
# 5. STATIC METHODS - Methods that don't need self or cls
# ============================================================================

class MathHelper:
    """Static methods for calculations"""

    @staticmethod
    def add(a, b):
        """Add two numbers"""
        return a + b

    @staticmethod
    def multiply(a, b):
        """Multiply two numbers"""
        return a * b

    @staticmethod
    def is_even(number):
        """Check if number is even"""
        return number % 2 == 0


print("\n--- Static Methods Example ---")
print(MathHelper.add(10, 5))
print(MathHelper.multiply(4, 7))
print(f"Is 8 even? {MathHelper.is_even(8)}")


# ============================================================================
# 6. PROPERTIES - Making attributes act like methods
# ============================================================================

class Temperature:
    """Demonstrates @property decorator"""

    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        """Get temperature in Celsius"""
        return self._celsius

    @property
    def fahrenheit(self):
        """Convert to Fahrenheit"""
        return (self._celsius * 9/5) + 32

    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius"""
        if value < -273.15:
            print("Temperature cannot be below absolute zero!")
        else:
            self._celsius = value


print("\n--- Properties Example ---")
temp = Temperature(25)
print(f"Celsius: {temp.celsius}°C")
print(f"Fahrenheit: {temp.fahrenheit}°F")
temp.celsius = 100
print(f"New Celsius: {temp.celsius}°C")


# ============================================================================
# 7. PRACTICAL EXAMPLE - Building a simple system
# ============================================================================

class Product:
    """Represents a product in an online store"""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_value(self):
        """Total value of this product in inventory"""
        return self.price * self.quantity

    def restock(self, amount):
        """Add to inventory"""
        self.quantity += amount
        print(f"Restocked {amount} units of {self.name}")

    def sell(self, amount):
        """Sell product"""
        if amount <= self.quantity:
            self.quantity -= amount
            print(f"Sold {amount} units of {self.name}")
        else:
            print(f"Not enough {self.name} in stock!")

    def __str__(self):
        return f"{self.name}: ${self.price} x {self.quantity} = ${self.get_value()}"


class Cart:
    """Shopping cart that holds products"""

    def __init__(self):
        self.items = []  # List of products

    def add_item(self, product, quantity):
        """Add product to cart"""
        if quantity <= product.quantity:
            self.items.append((product, quantity))
            product.sell(quantity)
            print(f"Added {quantity} x {product.name} to cart")
        else:
            print(f"Cannot add {quantity} of {product.name} - not enough in stock")

    def get_total(self):
        """Calculate total price"""
        total = 0
        for product, quantity in self.items:
            total += product.price * quantity
        return total

    def show_cart(self):
        """Display cart contents"""
        print("\n--- Shopping Cart ---")
        for product, quantity in self.items:
            print(f"{product.name}: {quantity} x ${product.price} = ${product.price * quantity}")
        print(f"Total: ${self.get_total()}")


print("\n--- Practical Example: Online Store ---")
laptop = Product("Laptop", 999, 10)
mouse = Product("Mouse", 25, 50)
keyboard = Product("Keyboard", 75, 30)

print(laptop)
print(mouse)
print(keyboard)

cart = Cart()
cart.add_item(laptop, 1)
cart.add_item(mouse, 2)
cart.add_item(keyboard, 1)
cart.show_cart()

print(f"\nLaptop inventory: {laptop.quantity}")
print(f"Mouse inventory: {mouse.quantity}")


# ============================================================================
# 8. KEY CONCEPTS SUMMARY
# ============================================================================

"""
KEY TAKEAWAYS:

1. CLASS - Blueprint for objects
   Syntax: class ClassName:

2. OBJECT/INSTANCE - Actual thing created from a class
   Syntax: obj = ClassName()

3. ATTRIBUTES - Data/properties
   self.name = "value"

4. METHODS - Functions inside a class
   def method_name(self):

5. SELF - Reference to the specific object
   Always first parameter in methods

6. __init__ - Constructor, runs when object is created
   def __init__(self, parameters):

7. INHERITANCE - Child class gets parent's code
   class Child(Parent):

8. POLYMORPHISM - Same method, different behavior
   Override parent methods in child classes

9. ENCAPSULATION - Keep data and methods together
   Use _private for "don't touch these"

10. ABSTRACTION - Hide complexity, show simple interface
    Users just call methods, don't worry about implementation

WHY USE OOP?

✓ ORGANIZED - Group related code together
✓ REUSABLE - Write once, use many times (inheritance)
✓ MAINTAINABLE - Easy to find and fix code
✓ SCALABLE - Easier to build big systems
✓ REAL-WORLD - Models real objects and relationships
"""
