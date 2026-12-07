import random

class Item:
    def __init__(self):
        self.name = 'Item'
        self.damage_min = 0
        self.damage_max = 0

    def inflict_damage(self):
        return random.randint(self.damage_min, self.damage_max)
