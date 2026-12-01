
import random
import math

def h(state):
    count = 0

    for i in range(4):
        for j in range(i + 1, 4):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                count += 1

    return count

def simulated_annealing():
    random.seed(1)

    current = [random.randint(0, 3) for i in range(4)]
    T = 10.0
    cooling = 0.95
    step = 1

    while h(current) != 0 and T > 0.01:

        print("State", step, ":", current, "h =", h(current))

        neighbor = current[:]
        col = random.randint(0, 3)
        row = random.randint(0, 3)

        while row == neighbor[col]:
            row = random.randint(0, 3)

        neighbor[col] = row

        print("Neighbor:", neighbor, "h =", h(neighbor))

        if h(neighbor) < h(current):
            current = neighbor

        elif random.random() < math.exp((h(current) - h(neighbor)) / T):
            current = neighbor

        T = T * cooling
        step += 1

    if h(current) == 0:
        print("Solution found:", current)
        print("Heuristic:", h(current))
    else:
        print("Solution not found")

simulated_annealing()
