from bots.test_bot import test_bot, print_test_results

from bots.Score_Bot import Score_Bot
from bots.Order_Bot import Order_Bot
from bots.Random_Bot import Random_Bot
from bots.Simple_Greedy_Bot import Simple_Greedy_Bot
from bots.Simple_Greedy_Bot_v2 import Simple_Greedy_Bot_v2

from bots.Gemini_Bot import Expectimax_Bot

bot = Expectimax_Bot
results = test_bot(bot, 100)
print_test_results(results, bot_name=bot.__name__)