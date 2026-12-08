import random, math
random.seed(42)

stocks = ["Stock A", "Stock B", "Stock C", "Stock D"]
returns = [0.12, 0.10, 0.15, 0.09]
covariance = [
    [0.040, 0.010, 0.012, 0.008],
    [0.010, 0.030, 0.009, 0.007],
    [0.012, 0.009, 0.050, 0.011],
    [0.008, 0.007, 0.011, 0.025],
]
risk_free = 0.03
n = len(stocks)

def normalize(weights):
    weights = [max(0.0, w) for w in weights]
    total = sum(weights)
    return [w / total for w in weights] if total else [1/n]*n

def sharpe(weights):
    portfolio_return = sum(weights[i] * returns[i] for i in range(n))
    variance = sum(weights[i]*weights[j]*covariance[i][j] for i in range(n) for j in range(n))
    risk = math.sqrt(max(variance, 1e-12))
    return (portfolio_return-risk_free)/risk

def pso(swarm_size=40, iterations=150):
    positions = [normalize([random.random() for _ in range(n)]) for _ in range(swarm_size)]
    velocities = [[random.uniform(-0.1, 0.1) for _ in range(n)] for _ in range(swarm_size)]
    personal = [p[:] for p in positions]
    pbest = [sharpe(p) for p in positions]
    g = max(range(swarm_size), key=lambda i:pbest[i])
    global_best, global_score = personal[g][:], pbest[g]
    for _ in range(iterations):
        for i in range(swarm_size):
            for d in range(n):
                r1, r2 = random.random(), random.random()
                velocities[i][d] = (0.7*velocities[i][d] +
                    1.4*r1*(personal[i][d]-positions[i][d]) +
                    1.4*r2*(global_best[d]-positions[i][d]))
                positions[i][d] += velocities[i][d]
            positions[i] = normalize(positions[i])
            score = sharpe(positions[i])
            if score > pbest[i]:
                personal[i], pbest[i] = positions[i][:], score
            if score > global_score:
                global_best, global_score = positions[i][:], score
    return global_best, global_score

if __name__ == "__main__":
    weights, score = pso()
    portfolio_return = sum(weights[i]*returns[i] for i in range(n))
    variance = sum(weights[i]*weights[j]*covariance[i][j] for i in range(n) for j in range(n))
    risk = math.sqrt(variance)
    print("OPTIMAL PORTFOLIO")
    for i in range(n): print(stocks[i], ":", round(weights[i]*100, 2), "%")
    print("Total Weight:", round(sum(weights), 2))
    print("Expected Return:", round(portfolio_return*100, 2), "%")
    print("Portfolio Risk:", round(risk*100, 2), "%")
    print("Maximum Sharpe Ratio:", round(score, 4))
    print("\nName: Mayank Joshi")
    print("USN: 1WA24CS168")
