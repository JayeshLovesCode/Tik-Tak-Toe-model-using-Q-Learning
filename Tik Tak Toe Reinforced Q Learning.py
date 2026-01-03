import random
q_table = {}

def new_board():
    return [" "]*9

def moves(board):
    possibilities = []
    for i in range (9):
        if board[i] == " ":
            possibilities.append(i)
    return possibilities

def winner(board):
    king = ""
    if board[0] == board [1] == board [2] == "X":
        king = "X"
        return king
    elif board[3] == board [4] == board [5] == "X":
        king = "X"
        return king
    elif board[6] == board [7] == board [8] == "X":
        king = "X"
        return king
    elif board[0] == board [4] == board [8] == "X":
        king = "X"
        return king
    elif board[2] == board [4] == board [6] == "X":
        king = "X"
        return king
    elif board[0] == board [3] == board [6] == "X":
        king = "X"
        return king
    elif board[1] == board [4] == board [7] == "X":
        king = "X"
        return king
    elif board[2] == board [5] == board [8] == "X":
        king = "X"
        return king
    elif board[0] == board [1] == board [2] == "O":
        king = "O"
        return king
    elif board[3] == board [4] == board [5] == "O":
        king = "O"
        return king
    elif board[6] == board [7] == board [8] == "O":
        king = "O"
        return king
    elif board[0] == board [4] == board [8] == "O":
        king = "O"
        return king
    elif board[2] == board [4] == board [6] == "O":
        king = "O"
        return king
    elif board[0] == board [3] == board [6] == "O":
        king = "O"
        return king
    elif board[1] == board [4] == board [7] == "O":
        king = "O"
        return king
    elif board[2] == board [5] == board [8] == "O":
        king = "O"
        return king
    for i in board:
        if i == " ":
            return None
    king = "DRAW"
    return king

alpha = 0.1
gamma = 0.9

for i in range(1000000):
    match = new_board()
    while True:
        if "".join(match) not in q_table.keys():
            q_table["".join(match)] = [0] * 9
        list_moves = moves(match)

        max_val = float("-inf")
        for i in list_moves:
            if q_table["".join(match)][i] > max_val:
                max_val = q_table["".join(match)][i]
                highest_qvalue_index = i
        

        if random.random() >= 0.9:
            highest_qvalue_index = list_moves[random.randint(0, len(list_moves)-1)]
            match_temp = match[:]
            match_temp[highest_qvalue_index] = "X"
        else:
            match_temp = match[:]
            match_temp[highest_qvalue_index] = "X"

        if winner(match_temp) == "X":
            reward = 1
            q_table["".join(match)][highest_qvalue_index] += alpha * (reward - q_table["".join(match)][highest_qvalue_index])
            break
        elif winner(match_temp) == "O":
            reward = -1
            q_table["".join(match)][highest_qvalue_index] += alpha * (reward - q_table["".join(match)][highest_qvalue_index])
            break
        elif winner(match_temp) == "DRAW":
            reward = 0
            q_table["".join(match)][highest_qvalue_index] += alpha * (reward - q_table["".join(match)][highest_qvalue_index])
            break
        else:
            list_moves = moves(match_temp)
            O_move_index = list_moves[random.randint(0, len(list_moves)-1)]
            match_temp[O_move_index] = "O"

            if winner(match_temp) == "X":
                reward = 1
                q_table["".join(match)][highest_qvalue_index] += alpha * (reward - q_table["".join(match)][highest_qvalue_index])
                break
            elif winner(match_temp) == "O":
                reward = -1
                q_table["".join(match)][highest_qvalue_index] += alpha * (reward - q_table["".join(match)][highest_qvalue_index])
                break
            elif winner(match_temp) == "DRAW":
                reward = 0
                q_table["".join(match)][highest_qvalue_index] += alpha * (reward - q_table["".join(match)][highest_qvalue_index])
                break
            else:
                reward = 0
                if "".join(match_temp) not in q_table.keys():
                    q_table["".join(match_temp)] = [0] * 9
                
                max_q = float("-inf")
                for i in list_moves:
                    if q_table["".join(match_temp)][i] > max_q:
                        max_q = q_table["".join(match_temp)][i]
                q_table["".join(match)][highest_qvalue_index] += alpha * (reward + gamma * max_q - q_table["".join(match)][highest_qvalue_index])
                match = match_temp

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def agent_move(board):
    state = "".join(board)
    if state not in q_table:
        q_table[state] = [0]*9
    list_moves = moves(board)
    qvals = [(q_table[state][i], i) for i in list_moves]
    action = max(qvals)[1]   # greedy move 
    return action

def play():
    print("You are O, agent is X")
    
    while True:
        board = new_board()
        print_board(board)

        while True:  # loop for a single game
            # Agent move (X)
            x_move = agent_move(board)
            board[x_move] = "X"
            print("\nAgent plays:")
            print_board(board)

            if winner(board):
                print("Result:", winner(board))
                break

            # Human move (O)
            list_moves = moves(board)
            move = int(input(f"Your move {list_moves}: "))
            while move not in list_moves:
                move = int(input(f"Invalid. Choose from {list_moves}: "))
            board[move] = "O"
            print_board(board)

            if winner(board):
                print("Result:", winner(board))
                break

        again = input("Play again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break

play()