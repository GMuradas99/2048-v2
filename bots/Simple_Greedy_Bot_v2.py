import random
import numpy as np

from board import Board
from bots.Bot_2048 import Bot_2048

class Simple_Greedy_Bot_v2(Bot_2048):
    def __init__(self, board):
        """
        Picks the move that returns the max sum of the board.
        """
        self.board = board

    def next_move(self) -> bool:
        possible_moves = self.board.get_available_moves()

        if len(possible_moves) == 0:
            return False
        
        moves_values = []

        for direction in possible_moves:
            temp_board = Board()
            temp_board.copy_board(self.board)
            temp_board.move(direction, spawn_cell=False)
            moves_values.append((direction, np.sum(temp_board.board)))

        moves_values.sort(key=lambda x: x[1], reverse=True)

        self.board.move(moves_values[0][0])

        return True