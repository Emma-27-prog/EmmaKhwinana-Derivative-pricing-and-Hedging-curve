# EmmaKhwinana-Derivative pricing and Hedging curve using Python
Pricing European options using Black-Scholes, Binomial Tree and Monte Carlo : Option pricing and Hedging using python 

I built this to understand how options are priced. I used 3 different methods and they all gave almost the same answer

My example: Stock price(S) = 100, Strike(K) = 100, Time = 1 year, Interest rate(r) = 5%, Volatility(sigma) = 20%

# 1. What is an Option?

A Call = The right to BUY at a set price. You make money if the stock goes UP.
Payoff = max(S - K, 0)
A Put = The right to SELL at a set price. You make money if the stock goes DOWN
Payoff = max(K - S, 0)

# 2. Method 1: Black-Scholes

Continous time. d1 and d2 measure how likely the option is to make money
Result: Call = 10.45, Put = 5.57
Best for: Simple European options. Fast and exact

# 3. Method 2: Binomial Tree

Discrete-time. Stock goes UP by u or DOWN by d each step
Imagine the stock can only go UP or DOWN each step, like a tree branching out. We work backwards from the end to find today's price
Result: Call = 10.43, Put = 5.55
Best for: American options, where you can exercise early
The more steps we use, the closer it gets to Black-Scholes

# 4. Method 3: Monte Carlo

We pretend the future happens 100,000(N) times with random moves, then take the average payoffs and discounts it
100,000 simulations cluster around mean 105.15, payoff only when ST > 100
Result: Call = 10.51, Put = 5.57
Best for: Complicated / exotic options:Path dependent options
The more simulations we do, the closer it gets to Black-Scholes

# 5. Hedging & Greeks - How Do We Protect Ourselves? - Managing the risk 

Delta call = 0.637 - If I sell 1 call, I buy 0.637 shares to stay safe
Delta Put = -0.363
Gamma = 0.0188 - How fast Delta changes when price moves
Vega = 0.375 - How much price changes if volatility moves 1%
Theta call per day = -0.0176, put = -0.0045 per day:How much value we lose each day just because time passes

# Conclusion

All 3 methods agree: around 10.45 for the Call, they converge.
If we Delta hedge, we are protected if the stock moves a little.Delta hedging makes the portfolio risk neutral.
