import numpy as np

from tqdm import tqdm
from time import perf_counter

from board import Board

def test_bot(bot_function, iterations):

    total_success = 0
    total_fail = 0
    num_moves_fail = []
    num_moves_success = []
    time_fail = []
    time_success = []

    for _ in tqdm(range(iterations)):
        board = Board()
        board.init_board()

        bot = bot_function(board)

        success = False
        moves = 0
        start = perf_counter()
        while bot.next_move():
            moves += 1

            if np.max(board.board) == 11:
                success = True
                break
        loop_time = perf_counter() - start
        
            
        if success:
            time_success.append(loop_time)
            num_moves_success.append(moves)
            total_success += 1
        else:
            time_fail.append(loop_time)
            num_moves_fail.append(moves)
            total_fail += 1
    
    avg_moves_success = np.mean(num_moves_success) if num_moves_success else None
    avg_moves_fail = np.mean(num_moves_fail) if num_moves_fail else None

    avg_time_success = np.mean(time_success) if time_success else None
    avg_time_fail = np.mean(time_fail) if time_fail else None

    success_rate = total_success / iterations
    fail_rate = total_fail / iterations

    return{
        'total_success': total_success,
        'total_fail': total_fail,
        'avg_moves_success': avg_moves_success,
        'avg_moves_fail': avg_moves_fail,
        'avg_time_success': avg_time_success,
        'avg_time_fail': avg_time_fail,
        'success_rate': success_rate,
        'fail_rate': fail_rate
    }
