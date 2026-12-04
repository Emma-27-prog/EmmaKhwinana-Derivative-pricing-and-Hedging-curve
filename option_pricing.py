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

for i in range(N):
    Z = random.gauss(0, 1)
    # random future stock price
    ST = S * math.exp((r - 0.5 * sigma**2) * T + sigma * math.sqrt(T) * Z)
    
    call_payoffs.append(max(ST - K, 0))
    put_payoffs.append(max(K - ST, 0))

mc_call = math.exp(-r * T) * (sum(call_payoffs) / N)
mc_put = math.exp(-r * T) * (sum(put_payoffs) / N)

print("Monte Carlo Call:", round(mc_call, 2))
print("Monte Carlo Put:", round(mc_put, 2))
import math
def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def norm_pdf(x):
    return math.exp(-x**2/2) / math.sqrt(2*math.pi)

S,K,T,r,sigma = 100,100,1,0.05,0.2
d1 = (math.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*math.sqrt(T))
d2 = d1 - sigma*math.sqrt(T)

call_delta = norm_cdf(d1)
put_delta = norm_cdf(d1) - 1
gamma = norm_pdf(d1) / (S*sigma*math.sqrt(T))
vega = S*norm_pdf(d1)*math.sqrt(T)
theta_call = -S*norm_pdf(d1)*sigma/(2*math.sqrt(T)) - r*K*math.exp(-r*T)*norm_cdf(d2)
theta_put = -S*norm_pdf(d1)*sigma/(2*math.sqrt(T)) + r*K*math.exp(-r*T)*norm_cdf(-d2)

print("Call Delta:", round(call_delta,3), " Put Delta:", round(put_delta,3))
print("Gamma:", round(gamma,4))
print("Vega (per 1% vol):", round(vega/100,3))
print("Theta Call per day:", round(theta_call/365,4), " Put per day:", round(theta_put/365,4))

 
