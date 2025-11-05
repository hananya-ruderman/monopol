class Tile:
    def __init__(self, tile):
        self.name = tile["name"]
        self.type = tile["type"]
        self.sity = tile["sity"]
        

class PropertyTile(Tile):
    def __init__(self, tile):
        super().__init__(tile)
        self.price = tile["price"]
        self.rent = tile["rent"]

    def is_available(self, available = True):
        return True if available else False
    
    def buy_or_rent(self, buy_or_rent):
        if buy_or_rent == "buy":
            return self.price
        elif buy_or_rent == "rent":
            return self.rent
        
class RailTile(Tile, PropertyTile):
    def __init__(self, tile):
        super().__init__(tile)

class BonusTile(Tile):
    def __init__(self, tile):
        super().__init__(tile)
        self.amount = tile["amount"]

    def get_bonus(self):
        return self.amount
    

class TaxTile(Tile):
    def __init__(self, tile):
        super().__init__(tile)
        self.amount = tile["amount"]

    def collect_tax(self):
        return self.amount

class JailTile(Tile):
    def __init__(self, tile, skip):
        super().__init__(tile)
    """ skiping """
    

     

class GoToJailTile(Tile):
    def __init__(self, tile):
        super().__init__(tile)

    def the_way_to_the_jail(self):
        for tile in self.tiles:
            if self.tiles["type"] == "jail":
               new_tile  =  tile   
        return new_tile
        
class StartTile(Tile):
    def __init__(self, tile):
        super().__init__(tile)
    def start_passing(self, player_amount):
        player_amount += 200