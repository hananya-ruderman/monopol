from data import tiles_data

class Board:
    def __init__(self, tiles):
        self.tiles = tiles

    def create_board(self):
        self.board = self.tiles

    def board_moves(self, current_tile, dice_value):
        """
        makes moves on the board
        """
        current_index = self.tiles.index(current_tile)
        if len(self.tiles) -1 >= (current_index + dice_value):
            new_tile = self.tiles[current_index + dice_value]
        else:
            new_tile = self.tiles[(current_index + dice_value) - (len(self.tiles)-1)]
           
        return new_tile 
      

    # def return_current_index(self, current_tile):
    #     for tile in self.tiles:
    #         if tile["name"] != current_tile["name"]:
    #             continue
    #         current_index =  self.tiles.index(tile)
    #     return current_index
        
          
    
    # def start_tile(self):
    #     print("start tile")
    #     new_value = self.tiles[dice_value]
    #     # current_tile = self.tiles[current_index]
    #     return new_value



    
    

            
if __name__ == "__main__":
    my_board = Board(tiles_data)
    current = {"name": "קניון מלחה", "type": "property", "price": 400, "rent": 160, "city": "ירושלים"}
    print(my_board.board_moves(current, 34))
  

        