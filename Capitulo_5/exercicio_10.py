import random

def monte_carlo_prob_odd(n=1_000_000, seed=42):
    random.seed(seed)
    hits_odd = 0
    for _ in range(n):
        x = 2 * random.random()
        y = 2 * random.random()
        # região 1 (x<1,y>=1) ou região 3 (x>=1,y<1)
        if (x < 1 and y >= 1) or (x >= 1 and y < 1):
            hits_odd += 1
    return hits_odd / n

p = monte_carlo_prob_odd(200_000)
print(f"Estimativa Monte Carlo: {p:.4f}")
print("Valor exato: 0.5000")





#exercicio 15 e 17