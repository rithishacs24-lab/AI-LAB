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

    T = float(input("Enter initial temperature: "))
    cooling = float(input("Enter cooling rate: "))
    max_iter = int(input("Enter maximum iterations: "))

    current = [random.randint(0, 3) for i in range(4)]
    best = current[:]

    for i in range(max_iter):

        if h(current) == 0:
            break

        neighbor = current[:]

        col = random.randint(0, 3)
        row = random.randint(0, 3)

        while row == neighbor[col]:
            row = random.randint(0, 3)

        neighbor[col] = row

        if h(neighbor) < h(current):
            current = neighbor

        else:
            p = math.exp((h(current) - h(neighbor)) / T)

            if random.random() < p:
                current = neighbor

        if h(current) < h(best):
            best = current[:]

        T = T * cooling

    print("Best Solution:", best)
    print("Minimum Value:", h(best))

simulated_annealing()
