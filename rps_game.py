import random

# Available choices
options = ["r", "p", "s"]

print("🎮 Rock Paper Scissors Game")
print("Start 🏆")

user_score = 0
comp_score = 0

while True:
    user = input(
        "\nType Rock(r), Paper(p), Scissors(s) or 'exit' to quit: "
    ).lower()

    # Exit condition
    if user == "exit":
        print("Thanks for playing! Bye 👏")
        break

    # Validate input
    if user not in options:
        print("Invalid input! Please try again.")
        continue

    # Computer choice
    comp = random.choice(options)

    # Convert short form to full name
    names = {
        "r": "Rock",
        "p": "Paper",
        "s": "Scissors"
    }

    print("Your choice:", names[user])
    print("Computer choice:", names[comp])

    # Game logic
    if user == comp:
        print("It's a TIE 🤝")

    elif (
        (user == "r" and comp == "s") or
        (user == "p" and comp == "r") or
        (user == "s" and comp == "p")
    ):
        print("You WIN 🏆")
        user_score += 1

    else:
        print("Computer Wins 💻")
        comp_score += 1

    # Scores
    print(f"Score -> You: {user_score} | Computer: {comp_score}")

    # Play again
    ans = input("Do you want to play again? (Y/N): ").lower()

    if ans == "n":
        print("\nFinal Score")
        print(f"Your score: {user_score} | Computer score: {comp_score}")
        print("Game Over 👋")
        break