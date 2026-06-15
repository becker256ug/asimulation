import streamlit as st
import time
import random
import matplotlib.pyplot as plt

st.title("⚡ Live Aviator Strategy Dashboard")

mode = st.radio("Mode", ["Manual Input", "Auto Simulation"])

cashout_target = st.slider("Cashout Target", 1.1, 10.0, 2.5)

# ---------------- STATE ----------------
if "data" not in st.session_state:
    st.session_state.data = []


# ---------------- STRATEGY ----------------
def analyze(data):

    balance = 1000
    history = [balance]
    wins = losses = 0

    for m in data:

        bet = 100

        if m >= cashout_target:
            balance += bet * (cashout_target - 1)
            wins += 1
        else:
            balance -= bet
            losses += 1

        history.append(balance)

    return balance, wins, losses, history


# ---------------- MANUAL MODE ----------------
if mode == "Manual Input":

    new_value = st.number_input("Enter new multiplier", min_value=1.0, step=0.1)

    if st.button("Add Result"):
        st.session_state.data.append(new_value)

    st.write("Current Data:", st.session_state.data)

# ---------------- AUTO MODE ----------------
else:

    if st.button("Start Auto Simulation"):

        for _ in range(20):

            new_value = round(random.uniform(1.0, 10.0), 2)
            st.session_state.data.append(new_value)

            time.sleep(1)
            st.rerun()


# ---------------- ANALYSIS ----------------
if st.session_state.data:

    balance, wins, losses, history = analyze(st.session_state.data)

    st.subheader("📊 Live Results")
    st.write("Balance:", balance)
    st.write("Wins:", wins)
    st.write("Losses:", losses)

    fig, ax = plt.subplots()
    ax.plot(history)
    ax.set_title("Live Balance Chart")

    st.pyplot(fig)