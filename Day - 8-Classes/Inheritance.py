class Animal:
    def __init__(self,name):
        self.name=name

    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bow Bow")

class Cat(Animal):
    def sound(self):
        print("Meow Meow")
A0 = Animal("Husky")
A1 = Cat("Elly")
A2 = Dog("Snoopy")
A0.sound()
A1.sound()
A2.sound()
           