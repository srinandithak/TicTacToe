from board import *
import os

os.environ['TERM'] = 'xterm-256color'

values = {i: i for i in range(1, 10)}

playing = True
player = 0


while playing:
    # need to reset board
    os.system('clear')
    print_board(values)
    print("Player " + check_turn(player) + " enter desired space. q to quit.")
    choice = input()
    # checks if user quit game
    if choice == 'q':
        playing = False
    # checks that input is a integer between 1 and 9
    elif is_valid(choice, values):
        values[int(choice)] = check_turn(player)
        if check_win(values):
            print("The winner is player " + check_turn(player) + "!")
            playing = False
        player = player + 1
    else:
        input("Invalid input. Press any key to try again.")

    if player >= 9:
        playing = False
        print("It's a tie!")
