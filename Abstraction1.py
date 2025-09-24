from abc import ABC, abstractmethod
class aniaml(ABC):
    def move(self):
        pass
class Human(aniaml):
    def move(self):
        print("I can walk/run ")
class snake(aniaml):
    def move(self):
        print("I can slither")
class dog(aniaml):
    def move(self):
        print("I can bark")
class bird(aniaml):
    def move(self):
        print("I can fly")
Object1 = Human()
Object1.move()
Object2 = snake()
Object2.move()
Object3= dog()
Object3.move()
Object4 = bird()
Object4.move()