
def DLS(state, goal, path, visited, depth):
    if state == goal:
        return path

    if depth == 0:
        return "cutoff"

    visited.add(state)

    pos = state.index(0)
    moves = []

    if pos >= 3:
        moves.append(pos - 3)
    if pos < 6:
        moves.append(pos + 3)
    if pos % 3 != 0:
        moves.append(pos - 1)
    if pos % 3 != 2:
        moves.append(pos + 1)

    for move in moves:
        new_state = list(state)
        new_state[pos], new_state[move] = new_state[move], new_state[pos]
        new_state = tuple(new_state)

        if new_state not in visited:
            result = DLS(new_state, goal, path + [new_state], visited, depth - 1)

            if result != "cutoff" and result is not None:
                return result

    return "cutoff"

initial = (1, 2, 3, 4, 5, 6, 7, 0, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

depth = 0

while True:
    result = DLS(initial, goal, [initial], set(), depth)

    if result != "cutoff":
        if result is not None:
            print("Solution found:")
            for state in result:
                print(state[0:3])
                print(state[3:6])
                print(state[6:9])
                print()
        else:
            print("No solution found")
        break

    depth += 1
