
class Animal:
    def __init__(self, name, specie):
        self.name = name
        self.specie = specie

    def draw(self):
        print("WARNING: draw must be provided by subclass")

    def __str__(self):
        s = f"{self.name} the {self.specie}"
        return s


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, "dog")

    def draw(self):
        print(f"{self.name} \U0001F436")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "cat")

    def draw(self):
        print(f"{self.name} \U0001F431")



d = Dog("Pluto")
print(d)
c = Cat("Sylvester")
print(c)


animals = []
animals.append(Dog("Jack"))
animals.append(Cat("Garfield"))

for a in animals:
    a.draw()