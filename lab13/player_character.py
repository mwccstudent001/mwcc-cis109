from character import Character
import random

class PlayerCharacter(Character):
    def __init__(self):
        super().__init__()
        self.state['health'] = random.randint(8, 12)
        self.state['strength'] = random.randint(1, 20)
        self.state['dexterity'] = random.randint(1, 20)
        self.state['equipped_item'] = None
    
    def pickup(self, item):
        self.state['inventory'].append(item)

    def equip_item(self, item_index):
        self.state['equipped_item'] = self.state['inventory'][item_index]

    def attack(self, target):
        pass
