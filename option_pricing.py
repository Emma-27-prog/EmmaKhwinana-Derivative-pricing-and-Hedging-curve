import math
def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def black_scholes(S, K, T, r, sigma, option_type="call"):
    d1 = (math.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    if option_type == "call":
        return S * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)
    else:
        return K * math.exp(-r * T) * norm_cdf(-d2) - S * norm_cdf(-d1)
def binomial_call(S, K, T, r, sigma, N=100):
    dt = T / N
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp(r * dt) - d) / (u - d)
    prices = [S * (u**j) * (d**(N - j)) for j in range(N + 1)]
    values = [max(price - K, 0) for price in prices]
    for i in range(N - 1, -1, -1):
        values = [math.exp(-r * dt) * (p * values[j+1] + (1 - p) * values[j]) for j in range(i + 1)]
    return values[0]
def binomial_put(S, K, T, r, sigma, N=100):
    dt = T / N
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp(r * dt) - d) / (u - d)
 prices = [S * (u**j) * (d**(N - j)) for j in range(N + 1)]
    values = [max(K - price, 0) for price in prices]
    for i in range(N - 1, -1, -1):
        values = [math.exp(-r * dt) * (p * values[j+1] + (1 - p) * values[j]) for j in range(i + 1)]
    return values[0]
S, K, T, r, sigma = 100, 100, 1.0, 0.05, 0.2
print("Black-Scholes Call:", round(black_scholes(S, K, T, r, sigma, "call"), 2))
print("Black-Scholes Put:", round(black_scholes(S, K, T, r, sigma, "put"), 2))
print("Binomial Call:", round(binomial_call(S, K, T, r, sigma, 100), 2))
print("Binomial Put:", round(binomial_put(S, K, T, r, sigma, 100), 2))
import math, random

S, K, T, r, sigma = 100, 100, 1.0, 0.05, 0.2
N = 100000
random.seed(42)

call_payoffs = []
put_payoffs = []
