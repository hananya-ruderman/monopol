from board import Board
from monopoly.data import tiles_data
from monopoly.dice import Dice
from tiles import PropertyTile
from player import Player

class Game:
    counter = 0
    def __init__(self, board, players):
       pass

    def game(self):
       
        while Game.counter < 20 and player.total_money >= 0:
            for player in self.players:
                player.position = self.board.board_moves(player.position, self.dice )
                if player.position["type"] == "property":
                    if PropertyTile.is_available:
                        if Player.decisions():
                          player.total_money -= player.position["price"] 
                        


           

property_tile = PropertyTile()

