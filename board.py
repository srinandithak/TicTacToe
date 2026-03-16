def print_board(values):
    for x, y in values.items():
        print("[" + str(y) + "]",end="")
        if x % 3  == 0:
            print()

def check_turn(turn):
    if turn % 2 == 0:
        return "x"
    else:
        return "o"

def string_rep(values):
    res = ""
    for x in range(1, values.len()):
        res.join(values.get(x))
    return res

def is_valid(choice, values):
    if str.isdigit(choice) and int(choice) in values:
        if values[int(choice)] in ["x", "o"]:
            return False
        else:
            return True
    return False
def check_win(values):
    # Check horizontal wins
    if (values[1] == values[2] == values[3]) or (values[4] == values[5] == values[6]) or (values[7] == values[8] == values[9]):
        return True
    # Check vertical wins
    elif (values[1] == values[4] == values[7]) or (values[2] == values[5] == values[8]) or (values[3] == values[6] == values[9]):
        return True
    elif(values[1] == values[5] == values[9]) or (values[3] == values[5] == values[7]):
        return True
    else:
        return False
