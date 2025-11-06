
class Animal:
    animal_count = 0

    def __init__(self, name, age, weight):
        self._name = name
        self._age = age
        self._weight = weight
        Animal.animal_count += 1

    def make_sound(self):
        print("I am an animal.")

    def feed(self, amount):
        self._weight += amount

    def get_info(self):
        return f"Name: {self._name}, Age: {self._age}, Weight: {self._weight}"

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        self._weight = max(0, value)

    @classmethod
    def get_animal_count(cls):
        print(f"Total animals: {cls.animal_count}")

    @staticmethod
    def is_healthy(weight):
        return weight > 5


class Dog(Animal):
    def __init__(self, name, age, weight, breed):
        super().__init__(name, age, weight)
        self.breed = breed

    def make_sound(self):
        print("Woof")

    def get_info(self):
        return f"Dog - Name: {self._name}, Age: {self._age}, Weight: {self._weight}, Breed: {self.breed}"


class Cat(Animal):
    def __init__(self, name, age, weight, color):
        super().__init__(name, age, weight)
        self.color = color

    def make_sound(self):
        print("Meow")

    def get_info(self):
        return f"Cat - Name: {self._name}, Age: {self._age}, Weight: {self._weight}, Color: {self.color}"


class Shelter:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def feed_all(self, amount):
        for animal in self.animals:
            animal.feed(amount)

    def show_all_animals(self):
        for animal in self.animals:
            print(animal.get_info())


rex = Dog("Rex", 4, 12, "Labrador")
luna = Cat("Luna", 2, 6, "White")

print(rex.get_info())
rex.feed(3)
print(f"Healthy? {Animal.is_healthy(rex.weight)}")

Animal.get_animal_count()

shelter = Shelter()
shelter.add_animal(rex)
shelter.add_animal(luna)
shelter.show_all_animals()
