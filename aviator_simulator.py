import random
import matplotlib.pyplot as plt

print("=== AVIATOR STRATEGY SIMULATOR ===")

# User Inputs
starting_balance = float(input("Enter starting bankroll: "))
bet_amount = float(input("Enter stake amount: "))
cashout_target = float(input("Enter cashout target: "))
rounds = int(input("Enter number of rounds: "))

print("\nSimulation Starting...\n")

# Variables
balance = starting_balance
balance_history = [balance]

wins = 0
losses = 0

# Simulation Loop
for round_num in range(1, rounds + 1):

    multiplier = round(random.uniform(1.0, 10.0), 2)

    if multiplier >= cashout_target:
        profit = (bet_amount * cashout_target) - bet_amount
        balance += profit
        wins += 1
        result = "WIN"
    else:
        balance -= bet_amount
        losses += 1
        result = "LOSS"

    balance_history.append(balance)

    print(
        f"Round {round_num} | "
        f"Multiplier: {multiplier}x | "
        f"{result} | "
        f"Balance: {balance:.2f}"
    )

# Results
print("\n========== RESULTS ==========")
print(f"Wins: {wins}")
print(f"Losses: {losses}")
print(f"Final Balance: {balance:.2f}")

if rounds > 0:
    win_rate = (wins / rounds) * 100
    print(f"Win Rate: {win_rate:.2f}%")

profit_loss = balance - starting_balance
print(f"Net Profit/Loss: {profit_loss:.2f}")

# Graph
plt.figure(figsize=(10, 5))
plt.plot(balance_history)
plt.title("Bankroll Growth During Simulation")
plt.xlabel("Round")
plt.ylabel("Balance")
plt.grid(True)
plt.show()