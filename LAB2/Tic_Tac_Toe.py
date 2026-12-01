
board = list("123456789")
player = "X"

wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

while True:
    print("\n" + " | ".join(board[0:3]))
    print("---------")
    print(" | ".join(board[3:6]))
    print("---------")
    print(" | ".join(board[6:9]))

    pos = int(input("Player " + player + " enter position (1-9): ")) - 1

    while board[pos] in "XO":
        pos = int(input("Position already taken. Enter again: ")) - 1

    board[pos] = player

    if any(board[a] == board[b] == board[c] == player for a, b, c in wins):
        print(player, "wins!")
        break

    if all(c in "XO" for c in board):
        print("Draw!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"
