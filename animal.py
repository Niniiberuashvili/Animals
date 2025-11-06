class Animal:
    def __init__(self, name, species, age):

        self.__name = name
        self.__species = species
        self.__age = age
        self.__health = 100
        self.__hunger = 0

    def play(self):
        self.__health = min(100, self.__health + 5)
        self.__hunger = min(100, self.__hunger + 5)
        print(f"{self.__name} played. Health: {self.__health}, Hunger: {self.__hunger}")


    def check(self):
        print(f"{self.__name} the {self.__species} - "
              f"Age: {self.__age}, Health: {self.__health}/100, Hunger: {self.__hunger}/100")

    @staticmethod
    def healthy(health):
        return health >= 70



dog = Animal("Tobi", "Dog", 4)
cat = Animal("Tomi", "Cat", 3)

dog.play()
cat.play()

dog.check()
cat.check()

print("Is Tobi healthy?", Animal.healthy(93))
print("Is Tomi healthy?", Animal.healthy(68))
