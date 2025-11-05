from abc import ABC 

class Player:
    def __init__(self, name, position = "start", total_money = 1500):
        self.name = name
        self.position =position
        self.total_money =total_money
        self.player_properties  = 0

    def properties(self, amount):
        self.player_properties += amount


    def decisions(self, player_decision):
        player_decision = input("do you want to buy this property?")
        return True if player_decision == "buy" else False
    

        


class Payment(ABC):
    def __init__(self):
        pass

    def purchase(self, amount, player_money):
        if player_money >= amount:
            player_money -= amount

    def taxation(self, amount, player_money):
        player_money -= amount
        
class Recivence(ABC):
    def __init__(self):
        super().__init__()

    def recieve_money(self, amount, player_money):
        player_money += amount



    

        
        
               

        