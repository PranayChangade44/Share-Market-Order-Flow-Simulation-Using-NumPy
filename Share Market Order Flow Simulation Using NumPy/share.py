import numpy as np
import matplotlib.pyplot as plt

# Simulation parameters
time_steps = 100
max_orders = 50

# Arrays to store data
buyers = np.zeros(time_steps)
sellers = np.zeros(time_steps)
pending_buy = np.zeros(time_steps)
pending_sell = np.zeros(time_steps)
completed_trades = np.zeros(time_steps)

# Initial pending orders
pending_buy[0] = 5
pending_sell[0] = 5

# Simulation loop
for t in range(1, time_steps):
    # New incoming orders
    new_buyers = np.random.randint(1, max_orders)
    new_sellers = np.random.randint(1, max_orders)

    buyers[t] = new_buyers
    sellers[t] = new_sellers

    # Total available orders
    total_buy = pending_buy[t-1] + new_buyers
    total_sell = pending_sell[t-1] + new_sellers

    # Trades executed
    trades = min(total_buy, total_sell)

    completed_trades[t] = trades

    # Remaining pending orders
    pending_buy[t] = total_buy - trades
    pending_sell[t] = total_sell - trades

# Visualization
plt.figure(figsize=(10, 6))

plt.plot(buyers, label="New Buyers")
plt.plot(sellers, label="New Sellers")
plt.plot(pending_buy, label="Pending Buy Orders")
plt.plot(pending_sell, label="Pending Sell Orders")
plt.plot(completed_trades, label="Completed Trades")

plt.xlabel("Time Step")
plt.ylabel("Number of Orders")
plt.title("Share Market Order Flow Simulation")
plt.legend()
plt.show()
