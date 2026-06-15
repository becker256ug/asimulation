import streamlit as st

st.title("🧠 Aviator Multi-Strategy Decision Bot")

# ---------------- INPUT ----------------
multipliers_input = st.text_area(
    "Enter recent multipliers (comma separated)",
    "1.20, 2.10, 1.05, 3.40, 1.15, 2.80, 1.10"
)

cashout_target = st.slider("Cashout Target", 1.1, 10.0, 2.5)

run = st.button("Run Analysis")

# ---------------- STRATEGY FUNCTIONS ----------------

def fixed_strategy(data):
    wins = losses = 0
    streak = max_streak = 0

    for m in data:
        if m >= cashout_target:
            wins += 1
            streak = 0
        else:
            losses += 1
            streak += 1
            max_streak = max(max_streak, streak)

    return wins, losses, max_streak


def martingale_strategy(data):
    balance = 1000
    bet = 100
    wins = losses = 0
    streak = max_streak = 0

    for m in data:
        if balance < bet:
            break

        if m >= cashout_target:
            balance += bet * (cashout_target - 1)
            bet = 100
            wins += 1
            streak = 0
        else:
            balance -= bet
            bet *= 2
            losses += 1
            streak += 1
            max_streak = max(max_streak, streak)

    return wins, losses, max_streak, balance


def fibonacci_strategy(data):
    fib = [100, 100]
    pos = 0
    balance = 1000

    wins = losses = 0
    streak = max_streak = 0

    for m in data:

        if pos >= len(fib):
            fib.append(fib[-1] + fib[-2])

        bet = fib[pos]

        if balance < bet:
            break

        if m >= cashout_target:
            balance += bet * (cashout_target - 1)
            pos = max(0, pos - 2)
            wins += 1
            streak = 0
        else:
            balance -= bet
            pos += 1
            losses += 1
            streak += 1
            max_streak = max(max_streak, streak)

    return wins, losses, max_streak, balance


# ---------------- RUN ANALYSIS ----------------
if run:

    data = [float(x.strip()) for x in multipliers_input.split(",") if x.strip()]

    st.subheader("📊 Strategy Comparison")

    f_w, f_l, f_s = fixed_strategy(data)
    m_w, m_l, m_s, m_bal = martingale_strategy(data)
    fi_w, fi_l, fi_s, fi_bal = fibonacci_strategy(data)

    st.write("### Fixed Strategy")
    st.write(f"Wins: {f_w}, Losses: {f_l}, Max Streak: {f_s}")

    st.write("### Martingale Strategy")
    st.write(f"Wins: {m_w}, Losses: {m_l}, Max Streak: {m_s}, Balance: {m_bal}")

    st.write("### Fibonacci Strategy")
    st.write(f"Wins: {fi_w}, Losses: {fi_l}, Max Streak: {fi_s}, Balance: {fi_bal}")

    # ---------------- BEST STRATEGY ----------------
    st.subheader("🏆 Best Strategy")

    results = {
        "Fixed": f_w - f_l,
        "Martingale": m_bal,
        "Fibonacci": fi_bal
    }

    best = max(results, key=results.get)

    st.success(f"Best Strategy: {best}")

    # ---------------- DECISION ----------------
    st.subheader("🧠 Decision Signal")

    if best == "Martingale":
        st.warning("⚠️ High Risk Strategy Dominant")
    elif best == "Fibonacci":
        st.info("⚡ Balanced Strategy Recommended")
    else:
        st.success("🟢 Stable Market Conditions (Fixed Strategy Works)")