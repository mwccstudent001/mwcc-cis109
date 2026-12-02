class Animal:
    def __init__(self):
        self.color = 'BLUE'

    def talk(self):
        print('I have nothing to say because I am just an abstract!')


class Mammal(Animal):
    def __init__(self):
        super().__init__()
        self.ear_length = 'LONG'

    def get_type(self):
        print('mammal')

class Dog(Mammal):
    def __init__(self):
        super().__init__()
        self.tail_length = 'SHORT'
        self.dog_type = 'mammal'

    def talk(self):
        print('Woof!')

class Cat(Mammal):
    def talk(self):
        print('Meow!')

my_dog = Dog()
print('This is my dog')
my_dog.talk
print('Type: '+my_dog.dog_type)
print('Mammal ear length: '+my_dog.ear_length)
print('Animal color: '+my_dog.color)

print('\nThis is a cat')
my_cat = Cat()
my_cat.talk()
