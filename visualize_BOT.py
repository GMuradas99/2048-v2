import pygame
import numpy as np

from board import Board
from bots.Score_Bot import Score_Bot
from bots.Order_Bot import Order_Bot
from bots.Random_Bot import Random_Bot
from bots.Simple_Greedy_Bot import Simple_Greedy_Bot
from bots.Simple_Greedy_Bot_v2 import Simple_Greedy_Bot_v2

from bots.Gemini_Bot import Expectimax_Bot

# ------------- BOT ------------

bot = Expectimax_Bot

# ---------- SETTINGS ----------
MOVE_DELAY = 300
SIZE = 4
WINDOW_SIZE = 500
PADDING = 10
BACKGROUND = (187, 173, 160)
EMPTY_CELL = (205, 193, 180)

TILE_COLORS = {
    1: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

def draw(board):
    screen.fill(BACKGROUND)

    cell_size = (WINDOW_SIZE - PADDING * (SIZE + 1)) // SIZE

    for row in range(SIZE):
        for col in range(SIZE):
            value = board.board[row][col]

            x = PADDING + col * (cell_size + PADDING)
            y = PADDING + row * (cell_size + PADDING)

            rect = pygame.Rect(x, y, cell_size, cell_size)

            display_value = 2**value
            color = TILE_COLORS.get(display_value, (60, 58, 50))
            pygame.draw.rect(screen, color, rect, border_radius=8)

            if value != 0:
                text = font.render(str(display_value), True, (0, 0, 0))
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)

    pygame.display.flip()

def game_over(board):
    return not (
        board.possible_left()
        or board.possible_right()
        or board.possible_up()
        or board.possible_down()
    )

# Setting up PyGame
pygame.init()
screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption("2048")
font = pygame.font.SysFont("arial", 40, bold=True)
small_font = pygame.font.SysFont("arial", 30)
clock = pygame.time.Clock()

# Init board
game = Board()
game.init_board()

# Init bot
bot = bot(game)

# Main Loop
running = True
while running:
    draw(game)

    if not bot.next_move() or not running:
        print("GAME OVER")
        print(np.max(game.board))
        pygame.time.wait(1000)
        break

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
    
    pygame.time.delay(MOVE_DELAY)

pygame.quit()