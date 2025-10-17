# Python

VALID_MOVES = {"rock", "paper", "scissors"}  # allowed choices
WIN_TARGET = 3  # first to 3 points wins

def decide_round_winner(p1_choice: str, p2_choice: str) -> int:
    """
    Return 1 if Player 1 wins the round, 2 if Player 2 wins, 0 if tie.
    Assumes inputs have already been validated to be in VALID_MOVES.
    """
    if p1_choice == p2_choice:
        return 0
    beats = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }
    return 1 if beats[p1_choice] == p2_choice else 2

def safe_input(prompt: str) -> str:
    """
    Get non-empty input; strip whitespace; raise ValueError on EOF/interrupt
    to be caught by the caller.
    """
    text = input(prompt)  
    text = text.strip().lower()
    if not text:
        return ""
    return text

def get_valid_move(player_label: str) -> str:
    """
    Keep asking the given player for a valid move or 'q' to quit.
    Returns one of VALID_MOVES; raises SystemExit if 'q' chosen.
    """
    while True:
        try:
            choice = safe_input(f"{player_label}, enter rock/paper/scissors (or 'q' to quit): ")
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Exiting game safely.")
            raise SystemExit(0)

        if choice == "q":
            print("Game ended by user request.")
            raise SystemExit(0)

        if choice in VALID_MOVES:
            return choice
        print("Invalid choice. Please enter 'rock', 'paper', or 'scissors'. Try again.")

def main():
    print("Welcome to Rock–Paper–Scissors (Two-Player). First to 3 points wins!")
    player_one_score = 0  # Player 1 running score
    player_two_score = 0  # Player 2 running score
    round_number = 1      # Track rounds

    # Main game loop runs until one player reaches WIN_TARGET
    while player_one_score < WIN_TARGET and player_two_score < WIN_TARGET:
        print(f"\nRound {round_number}")
        # Get validated moves from both players
        p1 = get_valid_move("Player 1")
        p2 = get_valid_move("Player 2")

        # Decide round outcome using conditionals
        outcome = decide_round_winner(p1, p2)
        if outcome == 0:
            print(f"Tie! You both chose {p1}. No points awarded.")
        elif outcome == 1:
            player_one_score += 1
            print(f"Player 1 wins the round! {p1} beats {p2}.")
        else:
            player_two_score += 1
            print(f"Player 2 wins the round! {p2} beats {p1}.")

        # Show current score after each round
        print(f"Score — P1: {player_one_score} | P2: {player_two_score}")
        round_number += 1  # increment loop counter

    # Determine final winner once loop condition breaks
    if player_one_score > player_two_score:
        print("\nPlayer 1 is the winner! Final Score:", player_one_score, "to", player_two_score)
    else:
        print("\nPlayer 2 is the winner! Final Score:", player_two_score, "to", player_one_score)

if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        pass
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
