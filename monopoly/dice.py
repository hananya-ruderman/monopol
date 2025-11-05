import random

class Dice:
    def __init__(self):
        pass
    def throw_dice(self):
        outcome = random.randint(1, 6)
        return outcome