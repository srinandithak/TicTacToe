from board import *
import random
class Bot:

    epsilon = .1
    def __init__(self):
        self.boards = {}

    def add_board(self, values):
        b = string_rep(values)
        if self.boards.get(b) is None:
            self.boards[string_rep(values)] = [0] * 9

    #Choose move
    def choose_move(self, values):
        if random.random() <= Bot.epsilon:
            choice = random.randrange(0, 9)
            while not is_valid(choice, values):
                choice = random.randrange(0, 9)
            return choice
        else:
            q_vals = self.boards[string_rep(values)].copy()
            choice = q_vals.index(max(q_vals))
            while not is_valid(choice, values):
                q_vals[choice] = -float('inf')
                choice = q_vals.index(max(q_vals))
            return choice

    # Update Q val
