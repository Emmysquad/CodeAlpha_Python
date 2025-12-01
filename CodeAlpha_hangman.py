# This is a simple text-based Hangman game assigned to CodeAlpha python programming interns.
# The key concepts to be used: random, sys, while loop, if/else, strings, lists, sets, input/output
# We will keep track of total wins and losses


import random
import sys

total_wins = 0
total_losses = 0

def choose_word():
    """Return a random word from a small predefined list."""
    words = ["python", "codealpha", "intern", "program", "projects"]
    return random.choice(words).lower()

def display_state(word, revealed_indices):
    """Return the current masked word showing letters only at revealed indices."""
    return " ".join([word[i] if i in revealed_indices else "_" for i in range(len(word))])

def get_guess(guessed_letters, word):
    """Ask the player for a single alphabetical letter that hasn't been guessed yet,
    applying the special rule: if already guessed AND appears only once in the word -> reject."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1:
            print("➡️ Please enter exactly one character.")
            continue
        if not guess.isalpha():
            print("➡️ Please enter a letter (a-z).")
            continue
        if guess in guessed_letters and word.count(guess) == 1:
            print("You have already chosen it, try another")
            continue
        return guess

def play_hangman():
    """Plays a single round of hangman."""
    print("Welcome to Hangman! Guess the word one letter at a time.")
    print("You've got 6 chances to guess a complete word. Good luck!\n")

    word = choose_word()
    guessed_letters = []
    revealed_indices = set()
    wrong_guesses = 0
    max_wrong = 6
    global total_wins, total_losses

    while True:
        masked = display_state(word, revealed_indices)
        print("Word:", masked)
        guessed_sorted = ', '.join(sorted(guessed_letters)) if guessed_letters else "(none)"
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong}   Letters guessed: {guessed_sorted}")

        # Check win condition
        if all(i in revealed_indices for i in range(len(word))):
            print("\n🎉 Congratulations, you guessed the word:", word)
            total_wins += 1
            break

        if wrong_guesses >= max_wrong:
            print("\n☠️  Game over! You've used all your guesses.")
            print("The word was:", word)
            total_losses += 1
            break

        guess = get_guess(guessed_letters, word)

        if guess not in guessed_letters:
            guessed_letters.append(guess)

        if guess in word:
            # reveal one random unrevealed occurrence
            all_indices = [i for i, ch in enumerate(word) if ch == guess]
            unrevealed = [i for i in all_indices if i not in revealed_indices]
            if unrevealed:
                chosen_index = random.choice(unrevealed)
                revealed_indices.add(chosen_index)
                print(f"✅ Good guess! '{guess}' is in the word and revealed at one position.\n")
            else:
                print(f"➡️ All positions for '{guess}' are already revealed. Try another letter.\n")
        else:
            wrong_guesses += 1
            print(f"❌ Nope — '{guess}' is NOT in the word.\n")

    print(f"Scoreboard: {total_wins} Wins | {total_losses} Losses")

    # Ask for replay
    while True:
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again in ("y", "yes"):
            print("\n" + "-"*40 + "\n")
            play_hangman()  # recursion is safe but will only run when this file is executed
            return
        if again in ("n", "no"):
            print("Thanks for playing. Goodbye!")
            print(f"Final Score: {total_wins} Wins | {total_losses} Losses")
            return
        print("Please answer 'y' or 'n'.")

# ✅ This ensures hangman only runs when this file is executed directly
if __name__ == "__main__":
    try:
        play_hangman()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame interrupted. Goodbye!")
        sys.exit(0)
