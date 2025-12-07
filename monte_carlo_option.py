import numpy as np
import matplotlib.pyplot as plt

# Monte Carlo simulation for European Call Option

def monte_carlo_call_price(S0, K, T, r, sigma, n_sims=10000):
    # Generate random price paths
    Z = np.random.standard_normal(n_sims)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)

    # Payoff for European call
    payoffs = np.maximum(ST - K, 0)

    # Discount back
    price = np.exp(-r * T) * np.mean(payoffs)
    return price, ST


# Example parameters
S0 = 100      # initial stock price
K = 105       # strike price
T = 1         # 1 year
r = 0.05      # 5% risk-free rate
sigma = 0.2   # volatility 20%

price, ST = monte_carlo_call_price(S0, K, T, r, sigma)

print("Estimated Call Option Price:", round(price, 4))

# Plot histogram
plt.hist(ST, bins=50)
plt.title("Simulated Stock Prices at Maturity")
plt.xlabel("Stock Price")
plt.ylabel("Frequency")
plt.savefig("plots/simulation.png")
plt.show()
