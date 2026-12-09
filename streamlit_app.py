import streamlit as st
import random
import string
from collections import Counter

st.set_page_config(
    page_title="Python Mini Project",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Number Guessing & Word Counter")
st.write("Welcome to my Python mini project!")

option = st.sidebar.radio(
    "Select Module",
    ["Home", "Guess the Number", "Word Counter"]
)

if option == "Home":
    st.header("Welcome!")
    st.write("Explore the two interactive Python applications.")
    st.info("🎯 Number Guessing Game")
    st.info("📝 Word Counter")

elif option == "Guess the Number":
    st.header("🎯 Guess the Secret Number")
    st.write("Find the secret number between 1 and 100.")

    if "secret" not in st.session_state:
        st.session_state.secret = random.randint(1, 100)
        st.session_state.tries = 0
        st.session_state.points = 100
        st.session_state.game_over = False

    if not st.session_state.game_over:
        guess = st.number_input(
            "Enter your number",
            min_value=1,
            max_value=100,
            value=50,
            step=1
        )

        if st.button("Check Answer"):
            st.session_state.tries += 1

            if guess == st.session_state.secret:
                st.success("🎉 Congratulations! Correct guess!")
                st.write("Your Score:", st.session_state.points)
                st.session_state.game_over = True

            elif st.session_state.tries == 5:
                st.error(
                    f"Game Over! The number was {st.session_state.secret}"
                )
                st.session_state.game_over = True

            else:
                st.session_state.points -= 10

                if guess < st.session_state.secret:
                    st.warning("Try a Higher Number!")
                else:
                    st.warning("Try a Lower Number!")

            st.write(
                f"Attempts Used: {st.session_state.tries}/5"
            )

    if st.button("Restart Game"):
        for key in ["secret", "tries", "points", "game_over"]:
            st.session_state.pop(key, None)
        st.rerun()

elif option == "Word Counter":
    st.header("📝 Text Word Analyzer")

    file = st.file_uploader(
        "Choose a text file",
        type=["txt"]
    )

    if file:
        text = file.read().decode("utf-8")

        cleaned_text = text.lower().translate(
            str.maketrans("", "", string.punctuation)
        )

        words = cleaned_text.split()
        counts = Counter(words)

        col1, col2 = st.columns(2)

        col1.metric("Total Words", len(words))
        col2.metric("Unique Words", len(counts))

        st.subheader("Most Used Words")

        if counts:
            for word, count in counts.most_common(10):
                st.write(f"**{word}** — {count} times")
        else:
            st.info("No words found in this file.")
