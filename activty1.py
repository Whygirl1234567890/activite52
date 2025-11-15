# Import necessary Modules
from abc import ABC, abstractmethod

# Create base class
class Absclass(ABC):

    # Function to print a value
    def print(self, x):
        print("Passed value:", x)

    # Abstract Method
    @abstractmethod
    def task(self):
        pass


# Create sub class
class test_class(Absclass):
    def task(self):
        print("We are inside test_class task")


# object of test_class created
obj = test_class()
obj.task()
obj.print(100)
