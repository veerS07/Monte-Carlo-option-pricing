# Monte Carlo Option Pricing

This project uses a Monte Carlo simulation to estimate the price of a **European Call Option** under the Black–Scholes model.

## 📈 Method
We simulate thousands of stock price paths using geometric Brownian motion:

\[
S_T = S_0 e^{(r - 0.5\sigma^2)T + \sigma \sqrt{T} Z}
\]

Then compute the discounted payoff:

\[
C = e^{-rT} \mathbb{E}[\max(S_T - K, 0)]
\]

## Example Output

- Estimated Price: **~8–12** (varies by simulation)
- Histogram of simulated prices is saved as: `plots/simulation.png`

## How to Run
```bash
pip install -r requirements.txt
python monte_carlo_option.py
