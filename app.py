import streamlit as st
import numpy as np
import random
from sklearn.tree import DecisionTreeClassifier

# ----- Encoding -----
move_map = {"rock": 0, "paper": 1, "scissors": 2}
reverse_map = {0: "rock", 1: "paper", 2: "scissors"}

# ----- Session State Initialization -----
if "user_score" not in st.session_state:
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.user_moves = []
    st.session_state.X = []
    st.session_state.y = []
    st.session_state.model = DecisionTreeClassifier()
    st.session_state.history = []

# ----- Functions -----
def get_computer_move():
    if len(st.session_state.X) < 3:
        return random.choice(list(move_map.keys()))

    last_move = np.array([[move_map[st.session_state.user_moves[-1]]]])
    prediction = st.session_state.model.predict(last_move)[0]
    predicted_user_move = reverse_map[prediction]

    # Counter strategy
    if predicted_user_move == "rock":
        return "paper"
    elif predicted_user_move == "paper":
        return "scissors"
    else:
        return "rock"

def decide_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

def play(user_input):
    st.session_state.user_moves.append(user_input)

    # Train model
    if len(st.session_state.user_moves) > 1:
        st.session_state.X.append([move_map[st.session_state.user_moves[-2]]])
        st.session_state.y.append(move_map[st.session_state.user_moves[-1]])
        st.session_state.model.fit(st.session_state.X, st.session_state.y)

    computer_move = get_computer_move()
    result = decide_winner(user_input, computer_move)

    if result == "user":
        st.session_state.user_score += 1
    elif result == "computer":
        st.session_state.computer_score += 1

    st.session_state.history.append({
        "User": user_input,
        "Computer": computer_move,
        "Result": result
    })

    return computer_move, result

# ----- UI -----
st.title("🤖 Rock Paper Scissors")
st.write("Play against an AI that learns your patterns!")

# Scoreboard
st.subheader("🏆 Score")
col1, col2 = st.columns(2)
col1.metric("You", st.session_state.user_score)
col2.metric("Computer", st.session_state.computer_score)

st.subheader("🎮 Choose Your Move")

col1, col2, col3 = st.columns(3)

user_choice = None

if col1.button("🪨 Rock"):
    user_choice = "rock"

if col2.button("📄 Paper"):
    user_choice = "paper"

if col3.button("✂️ Scissors"):
    user_choice = "scissors"

# Play round
if user_choice:
    computer_move, result = play(user_choice)

    st.write(f"### You chose: **{user_choice}**")
    st.write(f"### Computer chose: **{computer_move}**")

    if result == "tie":
        st.info("It's a tie!")
    elif result == "user":
        st.success("You win!")
    else:
        st.error("Computer wins!")

# Game history
st.subheader("📜 Game History")
if st.session_state.history:
    st.table(st.session_state.history)

# Reset button
if st.button("🔄 Reset Game"):
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.user_moves = []
    st.session_state.X = []
    st.session_state.y = []
    st.session_state.model = DecisionTreeClassifier()
    st.session_state.history = []
    st.experimental_rerun()