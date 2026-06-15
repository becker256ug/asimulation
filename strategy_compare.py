import random
import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------------
# SIMULATION SETTINGS
# ------------------------------------

STARTING_BALANCE = 10000
BASE_BET = 100
ROUNDS = 1000

# Probability model for simulation only
# NOT real Aviator odds
WIN_PROBABILITY = 0.40
CASHOUT_TARGET = 2.5


# ------------------------------------
# FIXED BET STRATEGY
# ------------------------------------

def fixed_bet():

    balance = STARTING_BALANCE
    bet = BASE_BET

    wins = 0
    losses = 0

    longest_losing_streak = 0
    current_losing_streak = 0

    history = [balance]

    for _ in range(ROUNDS):

        win = random.random() < WIN_PROBABILITY

        if win:
            profit = (bet * CASHOUT_TARGET) - bet
            balance += profit

            wins += 1
            current_losing_streak = 0

        else:
            balance -= bet

            losses += 1
            current_losing_streak += 1

            longest_losing_streak = max(
                longest_losing_streak,
                current_losing_streak
            )

        history.append(balance)

    return {
        "Strategy": "Fixed Bet",
        "Final Balance": balance,
        "Profit": balance - STARTING_BALANCE,
        "Wins": wins,
        "Losses": losses,
        "Longest Losing Streak": longest_losing_streak,
        "History": history
    }


# ------------------------------------
# MARTINGALE
# ------------------------------------

def martingale():

    balance = STARTING_BALANCE
    bet = BASE_BET

    wins = 0
    losses = 0

    longest_losing_streak = 0
    current_losing_streak = 0

    history = [balance]

    for _ in range(ROUNDS):

        if balance < bet:
            break

        win = random.random() < WIN_PROBABILITY

        if win:

            profit = (bet * CASHOUT_TARGET) - bet
            balance += profit

            wins += 1

            current_losing_streak = 0
            bet = BASE_BET

        else:

            balance -= bet

            losses += 1
            current_losing_streak += 1

            longest_losing_streak = max(
                longest_losing_streak,
                current_losing_streak
            )

            bet *= 2

        history.append(balance)

    return {
        "Strategy": "Martingale",
        "Final Balance": balance,
        "Profit": balance - STARTING_BALANCE,
        "Wins": wins,
        "Losses": losses,
        "Longest Losing Streak": longest_losing_streak,
        "History": history
    }


# ------------------------------------
# FIBONACCI
# ------------------------------------

def fibonacci():

    fib = [100, 100]

    for _ in range(20):
        fib.append(fib[-1] + fib[-2])

    balance = STARTING_BALANCE

    wins = 0
    losses = 0

    longest_losing_streak = 0
    current_losing_streak = 0

    history = [balance]

    position = 0

    for _ in range(ROUNDS):

        bet = fib[position]

        if balance < bet:
            break

        win = random.random() < WIN_PROBABILITY

        if win:

            profit = (bet * CASHOUT_TARGET) - bet
            balance += profit

            wins += 1

            current_losing_streak = 0

            position = max(0, position - 2)

        else:

            balance -= bet

            losses += 1

            current_losing_streak += 1

            longest_losing_streak = max(
                longest_losing_streak,
                current_losing_streak
            )

            position = min(
                position + 1,
                len(fib) - 1
            )

        history.append(balance)

    return {
        "Strategy": "Fibonacci",
        "Final Balance": balance,
        "Profit": balance - STARTING_BALANCE,
        "Wins": wins,
        "Losses": losses,
        "Longest Losing Streak": longest_losing_streak,
        "History": history
    }


# ------------------------------------
# RUN ALL STRATEGIES
# ------------------------------------

results = [
    fixed_bet(),
    martingale(),
    fibonacci()
]


# ------------------------------------
# DISPLAY RESULTS
# ------------------------------------

print("\n========== RESULTS ==========\n")

for r in results:

    print(f"Strategy: {r['Strategy']}")
    print(f"Final Balance: {r['Final Balance']:.2f}")
    print(f"Profit: {r['Profit']:.2f}")
    print(f"Wins: {r['Wins']}")
    print(f"Losses: {r['Losses']}")
    print(f"Longest Losing Streak: {r['Longest Losing Streak']}")
    print("-" * 40)


# ------------------------------------
# SAVE CSV
# ------------------------------------

summary = pd.DataFrame([
    {
        "Strategy": r["Strategy"],
        "Final Balance": r["Final Balance"],
        "Profit": r["Profit"],
        "Wins": r["Wins"],
        "Losses": r["Losses"],
        "Longest Losing Streak": r["Longest Losing Streak"]
    }
    for r in results
])

summary.to_csv(
    "strategy_results.csv",
    index=False
)

print("\nCSV saved as strategy_results.csv")


# ------------------------------------
# GRAPH
# ------------------------------------

plt.figure(figsize=(12, 6))

for r in results:
    plt.plot(
        r["History"],
        label=r["Strategy"]
    )

plt.title("Strategy Comparison")
plt.xlabel("Round")
plt.ylabel("Balance")
plt.legend()
plt.grid(True)

plt.show()