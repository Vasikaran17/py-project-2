import random
import string
from collections import Counter


# =====================================
# 1. NUMBER GUESSING GAME
# =====================================

def number_guessing_game():

    print("\n================================")
    print("       NUMBER GUESSING GAME")
    print("================================")

    best_score = 0

    while True:

        secret_number = random.randint(1, 100)
        attempts = 5
        score = 100

        print("\nGuess a number between 1 and 100")
        print("You have 5 attempts!")

        while attempts > 0:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts -= 1

                if guess == secret_number:
                    print("\nCongratulations! Correct guess!")
                    print("Your score:", score)

                    if score > best_score:
                        best_score = score
                        print("New Best Score!")

                    break

                elif guess < secret_number:
                    print("Too Low! Try a higher number.")

                else:
                    print("Too High! Try a lower number.")

                score = max(0, score - 10)

                print("Attempts remaining:", attempts)

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        else:
            print("\nGame Over!")
            print("The correct number was:", secret_number)
            print("Your score:", score)

        print("Best Score:", best_score)

        replay = input("\nDo you want to play again? (yes/no): ").lower()

        if replay != "yes":
            print("Thanks for playing!")
            break


# =====================================
# 2. WORD COUNTER
# =====================================

def count_words(path):

    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("\nFile not found:", path)
        return None

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split text into words
    words = text.split()

    # Count word frequency
    word_counts = Counter(words)

    return word_counts


def word_counter():

    print("\n================================")
    print("          WORD COUNTER")
    print("================================")

    path = input("Enter text file name (default: sample.txt): ").strip()

    if not path:
        path = "sample.txt"

    counts = count_words(path)

    if counts is None:
        return

    if not counts:
        print("\nThe file is empty. No words found.")
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print("\n========== WORD ANALYSIS ==========")

    print("Total Words:", total_words)
    print("Unique Words:", unique_words)

    print("\nTop 10 Most Common Words")
    print("----------------------------------")
    print(f"{'Word':<15}{'Count':>10}")
    print("----------------------------------")

    for word, frequency in counts.most_common(10):
        print(f"{word:<15}{frequency:>10}")

    print("----------------------------------")


# =====================================
# 3. MAIN MENU
# =====================================

def main():

    while True:

        print("\n================================")
        print("       PYTHON PROJECT 02")
        print("================================")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThank you for using this program!")
            print("Have a nice day!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2 or 3.")


# =====================================
# 4. PROGRAM START
# =====================================

if __name__ == "__main__":
    main()