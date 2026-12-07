from character import Character
from item import Item
import random

class Monster(Character):
    def __init__(self):
        super().__init__()
        self.state['health'] = random.randint(4, 12)
        self.damage_min = 1
        self.damage_max = 6
