# animal_shelter.py

class Animal:
    def __init__(self, name):
        self.name = name
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print(f'{self.name} said Bark!')

class Cat(Animal):
    def make_sound(self):
        print(f'{self.name} said Meow!')

class ShelterManager:
    _shelter = None
    def __new__(cls):
        if cls._shelter is None:
            cls._shelter = super().__new__(cls)
        return cls._shelter
    def __init__(self):
        if not hasattr(self, '_initialized'):
            self._initialized = True
            self._animals = []

    def add_animal(self, animal:Animal):
        print(f'Adding {animal.name} to the shelter')
        self._animals.append(animal)

    def adopt_animal(self, animal:Animal):
        if animal not in self._animals:
            raise ValueError(f'{animal.name} is not in our shelter')
        self._animals.remove(animal)
        print(f'{animal.name} has been adopted! Mazel tov!')
        animal.make_sound()

class AnimalFactory:
    def __init__(self):
        self._animal_type_dict = {
            "cat": Cat,
            "dog": Dog
        }
    def make_animal(self, animal_type:str, animal_name:str):
        animal_type = animal_type.lower()
        if animal_type not in self._animal_type_dict:
            raise ValueError(f'Animal {animal_type} isn\'t known')
        animal = self._animal_type_dict[animal_type](animal_name)
        animal.make_sound()
        return animal

def main():
    print("## Testing Singleton ##")
    shelter_1 = ShelterManager()
    shelter_2 = ShelterManager()
    assert(shelter_1 is shelter_2)

    print("## Testing Factory ##")
    animal_factory = AnimalFactory()
    cat = animal_factory.make_animal("cat", "Kitty")
    dog = animal_factory.make_animal("dog", "Pupper")
    try:
        animal_factory.make_animal("ostrich", "bigbird")
    except ValueError as e:
        print(e)
    
    print("## Testing shelter ##")
    shelter = shelter_1
    shelter.add_animal(cat)
    shelter.add_animal(dog)
    shelter.adopt_animal(cat)
    shelter.adopt_animal(dog)
    try:
        shelter.adopt_animal(dog)
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()