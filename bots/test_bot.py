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
    best_scores = []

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

        best_scores.append(np.max(board.board))
        
            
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

    avg_best_score = np.mean(best_scores)

    return{
        'total_success': total_success,
        'total_fail': total_fail,
        'avg_moves_success': avg_moves_success,
        'avg_moves_fail': avg_moves_fail,
        'avg_time_success': avg_time_success,
        'avg_time_fail': avg_time_fail,
        'success_rate': success_rate,
        'fail_rate': fail_rate,
        'avg_best_score': avg_best_score
    }

def print_test_results(results, bot_name="Bot"):
    def fmt(x, decimals=3):
        if x is None:
            return "N/A"
        return f"{x:.{decimals}f}"

    def progress_bar(value, width=30):
        filled = int(value * width)
        empty = width - filled
        return "█" * filled + "░" * empty

    success_rate = results["success_rate"]
    fail_rate = results["fail_rate"]

    print("\n" + "=" * 60)
    print(f" TEST RESULTS: {bot_name}")
    print("=" * 60)

    print("\nOutcome:")
    print(f"  Successes   : {results['total_success']}")
    print(f"  Failures    : {results['total_fail']}")

    print("\nRates:")
    print(f"  Success Rate: [{progress_bar(success_rate)}] {success_rate*100:.2f}%")
    print(f"  Fail Rate   : [{progress_bar(fail_rate)}] {fail_rate*100:.2f}%")

    print("\nPerformance:")
    print(f"  Avg Moves (Success): {fmt(results['avg_moves_success'])}")
    print(f"  Avg Moves (Fail)   : {fmt(results['avg_moves_fail'])}")

    print(f"  Avg Time (Success): {fmt(results['avg_time_success'], 5)} s")
    print(f"  Avg Time (Fail)   : {fmt(results['avg_time_fail'], 5)} s")

    print("\nScores:")
    print(f"  Avg Best Score: {fmt(results['avg_best_score'])}")

    print("=" * 60)
