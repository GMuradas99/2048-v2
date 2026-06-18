import random

from bots.Bot_2048 import Bot_2048

class Random_Bot(Bot_2048):
    def __init__(self, board):
        self.board = board

    def next_move(self) -> bool:
        possible_moves = self.board.get_available_moves()

        if len(possible_moves) == 0:
            return False
        
        move = random.choice(possible_moves)
        if move == 'r':
            self.board.move_right()
        if move == 'l':
            self.board.move_left()
        if move == 'u':
            self.board.move_up()
        if move == 'd':
            self.board.move_down()

        return True