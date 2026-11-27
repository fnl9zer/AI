import random

# Dataset
D = [
    [0, 4, 8, 6, 7, 9, 5],  # A
    [4, 0, 5, 7, 3, 8, 6],  # B
    [8, 5, 0, 4, 6, 3, 7],  # C
    [6, 7, 4, 0, 5, 6, 8],  # D
    [7, 3, 6, 5, 0, 4, 6],  # E
    [9, 8, 3, 6, 4, 0, 5],  # F
    [5, 6, 7, 8, 6, 5, 0],  # G
]
LOCS = [1, 2, 3, 4, 5, 6]   # index 0 = depot A

random.seed(42)             # fixed seed = reproducible

def dist(route):
    """Total round-trip distance: A -> route -> A."""
    prev, total = 0, 0
    for loc in route:
        total += D[prev][loc]
        prev = loc
    return total + D[prev][0]

def crossover(p1, p2):
    """Order crossover: always produces a valid permutation."""
    a, b = sorted(random.sample(range(6), 2))
    child = [None] * 6
    child[a:b+1] = p1[a:b+1]                       
    rest = [g for g in p2 if g not in child]       
    for i in range(6):
        if child[i] is None:
            child[i] = rest.pop(0)
    return child

# Initial population
POP, GENS = 100, 50
population = [random.sample(LOCS, 6) for _ in range(POP)]

for gen in range(GENS):
    population.sort(key=dist)                      # best first
    new_pop = population[:2]                       # ELITISM: keep best 2
    while len(new_pop) < POP:
        # TOURNAMENT SELECTION (size 3)
        p1 = min(random.sample(population, 3), key=dist)
        p2 = min(random.sample(population, 3), key=dist)
        child = crossover(p1, p2)
        # MUTATION: swap two genes with 20% chance
        if random.random() < 0.2:
            i, j = random.sample(range(6), 2)
            child[i], child[j] = child[j], child[i]
        new_pop.append(child)
    population = new_pop

best = min(population, key=dist)
print("Best route: A -> " + " -> ".join("ABCDEFG"[g] for g in best) + " -> A")
print("Total distance:", dist(best), "km")
