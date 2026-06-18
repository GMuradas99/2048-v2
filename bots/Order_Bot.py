import numpy as np

from board import Board
from bots.Bot_2048 import Bot_2048

class Order_Bot(Bot_2048):
    def __init__(self, board):
        self.board = board

    def snake_flatten(self, arr):
        h, _ = arr.shape
        result = []

        left = True  # first row: right-to-left

        for row in range(h - 1, -1, -1):
            if left:
                result.extend(arr[row, ::-1])
            else:
                result.extend(arr[row, :])

            left = not left

        return np.array(result)
    
    def get_snake_score(self, arr):
        arr = np.array([x for x in arr if x != 0])
        if arr.size < 2:
            return 0.0
        diffs = [arr[i + 1] - arr[i] for i in range(len(arr) - 1)]
        diffs = [1 if d < 0 else -1 if d > 0 else 0 for d in diffs]
        diffs = np.array(diffs)
        weights = np.array([0.5 ** i for i in range(len(diffs))])

        score = diffs * weights

        return np.sum(score)

    def next_move(self) -> bool:
        possible_moves = self.board.get_available_moves()

        if len(possible_moves) == 0:
            return False
        
        moves_values = []

        for direction in possible_moves:
            temp_board = Board()
            temp_board.copy_board(self.board)
            temp_board.move(direction, spawn_cell=False)

            snake_array = self.snake_flatten(temp_board.board)
            score = self.get_snake_score(snake_array)

            moves_values.append((direction, score))
            
        moves_values.sort(key=lambda x: x[1], reverse=True)

        self.board.move(moves_values[0][0])

        return True
    