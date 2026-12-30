class Parent:
    def hello(self):
        print("Hello from Parent class")
class Child(Parent):
    def hello(self):
        print("Hello from Child class")
child = Child()
child.hello()  # Output: Hello from Child class
child.hello()  # Output: Hello from Child class