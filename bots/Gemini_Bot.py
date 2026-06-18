import numpy as np
from board import Board
from bots.Bot_2048 import Bot_2048

class Expectimax_Bot(Bot_2048):
    def __init__(self, board, depth=3):
        self.board = board
        self.depth = depth
        self.score_matrix = self.snake_halving_array(self.board.board)

    def snake_halving_array(self, arr):
        h, w = arr.shape
        out = np.zeros_like(arr, dtype=float)

        value = 1.0
        row = h - 1
        left = True  

        while row >= 0:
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
        """Converts exponents to real board values for accurate scoring."""
        mask = arr != 0
        arr[mask] = 2 ** arr[mask]

    def evaluate_state(self, board_array):
        """
        Calculates the heuristic value of the board.
        Combines your snake matrix with a strong bonus for empty tiles.
        """
        temp_array = np.copy(board_array)
        self.square_board(temp_array)
        
        # 1. Positional Score
        position_score = np.sum(temp_array * self.score_matrix)
        
        # # 2. Empty Cell Bonus (Crucial for survival)
        # # We multiply by the max tile to scale the bonus as the game progresses
        # empty_cells = len(np.argwhere(board_array == 0))
        # max_tile = np.max(temp_array) if np.max(temp_array) > 0 else 1
        # empty_bonus = empty_cells * max_tile * 2.0 
        empty_bonus = 0

        return position_score + empty_bonus

    def expectimax(self, current_board, depth, is_player_turn):
        # Base Case: Reach max depth
        if depth == 0:
            return self.evaluate_state(current_board.board)

        if is_player_turn:
            # Maximizer Node: Player's turn to choose the best move
            moves = current_board.get_available_moves()
            if not moves:
                return self.evaluate_state(current_board.board) # Game Over state

            best_score = -float('inf')
            for direction in moves:
                temp_board = Board()
                temp_board.copy_board(current_board)
                temp_board.move(direction, spawn_cell=False)
                
                score = self.expectimax(temp_board, depth - 1, False)
                best_score = max(best_score, score)
                
            return best_score

        else:
            # Chance Node: Environment's turn to spawn a tile
            empty_cells = np.argwhere(current_board.board == 0)
            if len(empty_cells) == 0:
                return self.evaluate_state(current_board.board)

            expected_score = 0
            # 2048 spawns a '2' 90% of the time, and a '4' 10% of the time.
            # Assuming your board stores exponents: 1 = 2^1, 2 = 2^2
            prob_2 = 0.9 
            prob_4 = 0.1 

            for r, c in empty_cells:
                # Simulate a '2' spawning
                current_board.board[r, c] = 1 
                expected_score += prob_2 * self.expectimax(current_board, depth - 1, True)
                
                # Simulate a '4' spawning
                current_board.board[r, c] = 2 
                expected_score += prob_4 * self.expectimax(current_board, depth - 1, True)
                
                # Backtrack (undo the spawn)
                current_board.board[r, c] = 0 

            # Return the average expected score across all possible spawn locations
            return expected_score / len(empty_cells)

    def next_move(self) -> bool:
        possible_moves = self.board.get_available_moves()

        if len(possible_moves) == 0:
            return False
        
        best_move = None
        best_score = -float('inf')

        # Kick off the Expectimax tree
        for direction in possible_moves:
            temp_board = Board()
            temp_board.copy_board(self.board)
            temp_board.move(direction, spawn_cell=False)

            # Look ahead, starting with the Environment's turn (False)
            score = self.expectimax(temp_board, self.depth - 1, False)

            if score > best_score:
                best_score = score
                best_move = direction

        if best_move is not None:
            self.board.move(best_move)
            return True

        return False