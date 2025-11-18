import random
import time
import os

HISTORY_FILE = "rps_history.txt"

CHOICES = ["rock", "paper", "scissors"]

WIN_RULES = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}

def save_history(entry):
    with open(HISTORY_FILE, "a") as f:
        f.write(entry + "\n")

def ai_choice(player_last_choice=None):
    """
    Smart AI:
    If player chooses the same move repeatedly, AI chooses counter-move.
    Otherwise random.
    """
    if not player_last_choice:
        return random.choice(CHOICES)

    # AI tries to beat your last move
    counter = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
    if random.random() < 0.6:  # 60% chance AI plays strategically
        return counter[player_last_choice]
    
    return random.choice(CHOICES)

def print_slow(text):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(0.02)
    print()

def play_round(player_last_choice):
    player = input("\nChoose (rock/paper/scissors): ").lower().strip()
    while player not in CHOICES:
        player = input("Invalid choice. Enter rock, paper, or scissors: ").lower().strip()

    computer = ai_choice(player_last_choice)

    print("\nRock...")
    time.sleep(0.3)
    print("Paper...")
    time.sleep(0.3)
    print("Scissors...")
    time.sleep(0.3)
    print("Shoot!\n")

    print(f"You chose: {player}")
    print(f"Computer chose: {computer}\n")

    if player == computer:
        return "tie", player

    if WIN_RULES[player] == computer:
        return "win", player

    return "lose", player

def main():
    print("🎮 ADVANCED ROCK–PAPER–SCISSORS 🎮")

    print("\nMatch Options:")
    print("1. Best of 3")
    print("2. Best of 5")
    print("3. Custom")

    choice = input("Choose match type: ").strip()

    if choice == "1":
        rounds_to_win = 2
    elif choice == "2":
        rounds_to_win = 3
    else:
        total = int(input("How many rounds to win the match? "))
        rounds_to_win = total

    print(f"\nFirst to {rounds_to_win} wins the match!")

    wins = losses = ties = 0
    player_last_choice = None

    while wins < rounds_to_win and losses < rounds_to_win:
        outcome, player_last_choice = play_round(player_last_choice)

        if outcome == "win":
            wins += 1
            print_slow("🔥 You WIN this round!\n")
        elif outcome == "lose":
            losses += 1
            print_slow("💀 You LOST this round.\n")
        else:
            ties += 1
            print_slow("🤝 It's a TIE.\n")

        print(f"Score → You: {wins}  Computer: {losses}  Ties: {ties}")

    print("\n=== MATCH OVER ===")
    if wins > losses:
        print("🎉 YOU WIN THE MATCH! 🎉")
    else:
        print("💀 You lost the match.")

    summary = f"Match Result → You: {wins}, Computer: {losses}, Ties: {ties}"
    print("\n" + summary)
    save_history(summary)

    print("\nMatch saved in history file!")

if __name__ == "__main__":
    main()
