import random
random.seed(42)

# Join order optimization: each chromosome is a permutation of tables.
tables = ["Customers", "Orders", "Products", "Payments", "Shipments"]
row_counts = {"Customers": 1000, "Orders": 12000, "Products": 800, "Payments": 11000, "Shipments": 9000}

def query_cost(order):
    cost = 0.0
    intermediate = row_counts[order[0]]
    for table in order[1:]:
        intermediate = intermediate * row_counts[table] / 10000
        cost += intermediate
    return cost

def genetic_algorithm(pop_size=60, generations=100, mutation_rate=0.15):
    population = [random.sample(tables, len(tables)) for _ in range(pop_size)]
    best = None
    for _ in range(generations):
        population.sort(key=query_cost)
        if best is None or query_cost(population[0]) < query_cost(best):
            best = population[0][:]
        elite = [x[:] for x in population[:10]]
        next_population = elite[:]
        while len(next_population) < pop_size:
            p1, p2 = random.sample(population[:30], 2)
            cut = random.randint(1, len(tables)-1)
            child = p1[:cut] + [x for x in p2 if x not in p1[:cut]]
            if random.random() < mutation_rate:
                i, j = random.sample(range(len(tables)), 2)
                child[i], child[j] = child[j], child[i]
            next_population.append(child)
        population = next_population
    return best, query_cost(best)

if __name__ == "__main__":
    order, cost = genetic_algorithm()
    print("GENETIC ALGORITHM - QUERY JOIN ORDER")
    print("Optimal Join Order:", " -> ".join(order))
    print(f"Estimated Query Cost: {cost:.2f}")
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
