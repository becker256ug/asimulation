import streamlit as st
import random
import matplotlib.pyplot as plt

st.title("🎮 Aviator Strategy Simulator (Web Version)")

# -----------------------
# USER INPUTS (WEB UI)
# -----------------------
starting_balance = st.number_input("Starting Bankroll", value=10000)
bet_amount = st.number_input("Bet Amount", value=100)
cashout_target = st.slider("Cashout Target (x)", 1.1, 10.0, 2.5)
rounds = st.number_input("Number of Rounds", value=500)

strategy = st.selectbox(
    "Choose Strategy",
    ["Fixed Bet", "Martingale", "Fibonacci"]
)

run = st.button("Run Simulation")

# -----------------------
# SIMULATION LOGIC
# -----------------------
def simulate():

    balance = starting_balance
    history = [balance]

    wins = 0
    losses = 0
    losing_streak = 0
    max_losing_streak = 0

    fib = [bet_amount, bet_amount]
    pos = 0
    current_bet = bet_amount

    for _ in range(int(rounds)):

        multiplier = round(random.uniform(1.0, 10.0), 2)
        win = multiplier >= cashout_target

        # ---------------- FIXED ----------------
        if strategy == "Fixed Bet":
            bet = bet_amount

        # ---------------- MARTINGALE ----------------
        elif strategy == "Martingale":
            bet = current_bet

        # ---------------- FIBONACCI ----------------
        elif strategy == "Fibonacci":
            if pos >= len(fib):
                fib.append(fib[-1] + fib[-2])
            bet = fib[pos]

        # Skip if not enough balance
        if balance < bet:
            break

        # WIN
        if win:
            profit = (bet * cashout_target) - bet
            balance += profit
            wins += 1
            losing_streak = 0

            if strategy == "Martingale":
                current_bet = bet_amount

            if strategy == "Fibonacci":
                pos = max(0, pos - 2)

        # LOSS
        else:
            balance -= bet
            losses += 1
            losing_streak += 1
            max_losing_streak = max(max_losing_streak, losing_streak)

            if strategy == "Martingale":
                current_bet = bet * 2

            if strategy == "Fibonacci":
                pos += 1

        history.append(balance)

    return balance, wins, losses, max_losing_streak, history


# -----------------------
# RUN BUTTON
# -----------------------
if run:

    final_balance, wins, losses, max_streak, history = simulate()

    st.subheader("Results")
    st.write("Final Balance:", round(final_balance, 2))
    st.write("Wins:", wins)
    st.write("Losses:", losses)
    st.write("Longest Losing Streak:", max_streak)

    # GRAPH
    fig, ax = plt.subplots()
    ax.plot(history)
    ax.set_title("Balance Over Time")
    ax.set_xlabel("Round")
    ax.set_ylabel("Balance")

    st.pyplot(fig)