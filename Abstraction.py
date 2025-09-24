from abc import ABC ,abstractmethod

class Eparentclass(ABC):
    def print(self,x):
        print(f"The value of x is {x}")

    @abstractmethod
    def task (self):
        print("You are inside abstract class")
class childclass(Eparentclass):
    def task(self):
        print("You are inside child class")

Object1 = childclass()
Object1.task()
Object1.print(25)