import random, math
random.seed(42)
locations = {"Warehouse":(0,0), "A":(2,6), "B":(5,4), "C":(6,1), "D":(1,2), "E":(8,5)}
cities = list(locations)
n = len(cities)
distance = [[math.dist(locations[cities[i]], locations[cities[j]]) for j in range(n)] for i in range(n)]
def aco(ants=10, iterations=50, alpha=1.0, beta=2.0, rho=0.5, Q=100):
    pheromone = [[1.0 if i != j else 0.0 for j in range(n)] for i in range(n)]
    best_route, best_distance = None, float("inf")
    for _ in range(iterations):
        all_routes = []
        for _ in range(ants):
            route, unvisited = [0], set(range(1,n))
            while unvisited:
                cur = route[-1]
                choices = sorted(unvisited)
                probs = [(pheromone[cur][j]**alpha)*(1/distance[cur][j])**beta for j in choices]
                nxt = random.choices(choices, weights=probs, k=1)[0]
                route.append(nxt); unvisited.remove(nxt)
            route.append(0)
            length = sum(distance[route[k]][route[k+1]] for k in range(len(route)-1))
            all_routes.append((route,length))
        iteration_best = min(all_routes, key=lambda x:x[1])
        if iteration_best[1] < best_distance:
            best_route, best_distance = iteration_best[0][:], iteration_best[1]
        for i in range(n):
            for j in range(n): pheromone[i][j] *= (1-rho)
        route, dist = iteration_best
        for k in range(len(route)-1):
            a,b = route[k],route[k+1]
            pheromone[a][b] += Q/dist; pheromone[b][a] += Q/dist
    return best_route,best_distance
if __name__ == "__main__":
    route, dist = aco()
    print("OPTIMAL DELIVERY ROUTE")
    print(" -> ".join(cities[i] for i in route))
    print("Total Distance:", round(dist,2), "units")
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
