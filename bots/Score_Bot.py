import numpy as np

from board import Board
from bots.Bot_2048 import Bot_2048

class Score_Bot(Bot_2048):
    def __init__(self, board):
        self.board = board
        self.score_matrix = self.snake_halving_array(self.board.board)

    def snake_halving_array(self, arr):
        h, w = arr.shape
        out = np.zeros_like(arr, dtype=float)

        value = 1.0
        row = h - 1

        left = True  # initial direction: right-to-left along bottom row

        while row >= 0:
            # fill current row in snake direction
            if left:
                cols = range(w - 1, -1, -1)
            else:
                cols = range(w)

            for c in cols:
                if row < 0:
                    break
                out[row, c] = value
                value *= 0.5

            row -= 1
            left = not left

        return out

    def square_board(self, arr):
        mask = arr != 0
        arr[mask] = 2 ** arr[mask]

    def next_move(self) -> bool:
        possible_moves = self.board.get_available_moves()

        if len(possible_moves) == 0:
            return False
        
        moves_values = []

        for direction in possible_moves:
            temp_board = Board()
            temp_board.copy_board(self.board)
            temp_board.move(direction, spawn_cell=False)

            self.square_board(temp_board.board)

            score_matrix = temp_board.board * self.score_matrix

            score = np.sum(score_matrix)

            moves_values.append((direction, score))

        moves_values.sort(key=lambda x: x[1], reverse=True)

        self.board.move(moves_values[0][0])

        return True