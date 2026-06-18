import random

from bots.Bot_2048 import Bot_2048

class Random_Bot(Bot_2048):
    def __init__(self, board):
        """
        Picks a move at random
        """
        self.board = board

    def next_move(self) -> bool:
        possible_moves = self.board.get_available_moves()

        if len(possible_moves) == 0:
            return False
        
        move = random.choice(possible_moves)
        self.board.move(move)

        return True