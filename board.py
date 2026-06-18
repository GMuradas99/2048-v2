import numpy as np

class Board:
    def __init__(
        self, size: int = 4, 
        spawnable_cells = [1,2], 
        spawnable_weights = [0.9, 0.1],
        init_number_of_cells = 2,
        ) -> None:

        self.board = np.zeros((size, size), dtype=int)
        self.prev_board = np.zeros((size, size), dtype=int)
        self.allowed_back = False
        self.spawnable_cells = spawnable_cells
        self.spawnable_weights = spawnable_weights
        self.init_number_of_cells = init_number_of_cells
    
    def __str__(self) -> None:
        s = ''
        for row in self.board:
            for cell in row:
                s += str(cell) + ' '
            s += '\n'
        return s
    
    def spawn_cell(self) -> None:
        self.board[self.get_random_empty_cell()] = self.get_random_spawn_value()

    def init_board(self) -> None:
        for _ in range(self.init_number_of_cells):
            self.spawn_cell()

    def copy_board(self, existing_board) -> None:
        self.board = existing_board.board.copy()
        self.prev_board = existing_board.prev_board
        self.allowed_back = existing_board.allowed_back
        self.spawnable_cells = existing_board.spawnable_cells
        self.spawnable_weights = existing_board.spawnable_weights
        self.init_number_of_cells = existing_board.init_number_of_cells

    # GETTERS

    def get_random_spawn_value(self) -> None:
        return np.random.choice(self.spawnable_cells, p=self.spawnable_weights)

    def get_empty_cells(self) -> None:
        return np.where(self.board == 0)

    def get_random_empty_cell(self) -> None:
        rows,columns =  self.get_empty_cells()
        
        if len(rows) == 0:
            return 0
        
        idx = np.random.choice(len(rows))
        return (rows[idx], columns[idx])
    
    def get_available_moves(self, include_back = False) -> list:
        ret = []

        if self.possible_right():
            ret.append('r')
        if self.possible_left():
            ret.append('l')
        if self.possible_up():
            ret.append('u')
        if self.possible_down():
            ret.append('d')
        if include_back and self.possible_back():
            ret.append('b')

        return ret


    # CHECKERS FOR MOVE AVAILABILITY

    def possible_move_row_right(self, row) -> bool:
        row = np.asarray(row)
    
        # 1. Check for Merges: Adjacent identical non-zero values
        has_merge = np.any((row[:-1] == row[1:]) & (row[:-1] != 0))
        
        # 2. Check for Slides: A non-zero element must have a zero to its RIGHT
        # We look for any pair where the left item is NOT zero, and the right item IS zero
        has_slide = np.any((row[:-1] != 0) & (row[1:] == 0))
        
        return has_merge or has_slide
    
    def possible_move_row_left(self, row) -> bool:
        return self.possible_move_row_right(row[::-1])
        
    def possible_right(self) -> bool:
        ret = False
        for row in self.board:
            ret = ret or self.possible_move_row_right(row)
        
        return ret
    
    def possible_left(self) -> bool:
        ret = False
        for row in self.board:
            ret = ret or self.possible_move_row_left(row)
        
        return ret

    def possible_up(self) -> bool:
        ret = False
        for row in self.board.T:
            ret = ret or self.possible_move_row_left(row)
        
        return ret
    
    def possible_down(self) -> bool:
        ret = False
        for row in self.board.T:
            ret = ret or self.possible_move_row_right(row)
        
        return ret
    
    def possible_back(self) -> bool:
        return self.allowed_back
    
    # MOVERS

    def move_row_right(self, row) -> np.ndarray:
        # 1. Extract only the non-zero elements
        non_zeros = row[row != 0]
        
        # 2. Merge matching adjacent numbers from right to left
        merged = list(non_zeros)
        
        # Walk backwards through the list to merge towards the right
        i = len(merged) - 1
        while i > 0:
            if merged[i] == merged[i-1]:
                merged[i] += 1      # Add 1 to right element
                merged.pop(i-1)     # Remove the left element
                i -= 2              # Skip past the merged pair
            else:
                i -= 1
                
        # 3. Re-pad with zeros on the left to restore original length
        result = np.zeros_like(row)
        
        # If there are elements left, place them at the very end (right side)
        if merged:
            result[-len(merged):] = merged
            
        return result
    
    def move_right(self, spawn_cell: bool = True) -> None:
        self.prev_board = self.board.copy()
        self.allowed_back = True
        for i in range(self.board.shape[0]):
            self.board[i] = self.move_row_right(self.board[i])
        
        if spawn_cell:
            self.spawn_cell()

    def move_left(self, spawn_cell: bool = True) -> None:
        self.prev_board = self.board.copy()
        self.allowed_back = True
        for i in range(self.board.shape[0]):
            self.board[i] = self.move_row_right(self.board[i][::-1])[::-1]
        
        if spawn_cell:
            self.spawn_cell()
    
    def move_down(self, spawn_cell: bool = True) -> None:
        self.prev_board = self.board.copy()
        self.allowed_back = True
        for i in range(self.board.shape[1]):
            self.board[:, i] = self.move_row_right(self.board[:, i])
            
        if spawn_cell:
            self.spawn_cell()

    def move_up(self, spawn_cell: bool = True) -> None:
        self.prev_board = self.board.copy()
        self.allowed_back = True
        for i in range(self.board.shape[1]):
            self.board[:, i] = self.move_row_right(self.board[:, i][::-1])[::-1]
            
        if spawn_cell:
            self.spawn_cell()

    def move(self, direction: str, spawn_cell: bool = True) -> None:
        if direction == 'r':
            self.move_right(spawn_cell=spawn_cell)
        elif direction == 'l':
            self.move_left(spawn_cell=spawn_cell)
        elif direction == 'u':
            self.move_up(spawn_cell=spawn_cell)
        elif direction == 'd':
            self.move_down(spawn_cell=spawn_cell)
        elif direction == 'b':
            self.previous_board()

    def previous_board(self) -> None:
        self.board = self.prev_board.copy()
        self.allowed_back = False
