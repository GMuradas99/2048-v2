from abc import ABC, abstractmethod

class Bot_2048(ABC):
    def __init__(self, board):
        self.board = board

    @abstractmethod
    def next_move(self) -> bool:
        """
        Perform the next move.
        Must return a boolean.
        """
        pass