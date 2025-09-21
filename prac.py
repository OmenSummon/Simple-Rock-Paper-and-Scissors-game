
import random
choices ={
    'r': 'rock',
    'p': 'paper',
    's': 'scissors'
}
winning_combos = {
    'rock': 'scissors',
    'paper':'rock',
    'scissors':'paper'
}

def get_comp_choices():
    return random.choice(list(choices.values()))

def normalize_player_input(user_input):
    if not user_input:  # if empty string
        return None
    s = user_input.strip().lower()
    if s in choices:                  # if 'r', 'p', 's'
        return choices[s]
    elif s in choices.values():       # if 'rock', 'paper', 'scissors'
        return s
    else:
        return None

def decide_winner(player,comp):
    if player==comp:
        return 'tie'
    if (player,comp)in winning_combos:
        return player
    return comp
def decide_winner(player,comp):
    if player == comp:
        return 'tie'
    if player>comp:
        return player
    return comp
def play_round():
    while True:
        user_input = input("Your move([r]ock,[p]aper,[s]issors or 'q' ro quit):").strip()
        if user_input.lower() == 'q':
            return ('quit',None,None)
        player_choice=normalize_player_input(user_input)
        if player_choice is None:
            comp_choice = get_comp_choices()
            result = decide_winner(player_choice, comp_choice)
            return(result,player_choice,comp_choice)
        else:
            print("Invalid Input,Try r,p,s or q to quit.")
def play_of_best(n):
    if n % 2 == 0 or n <= 0:
        raise ValueError("n must be a positive odd number for best-of-n")
    wins_needed = n // 2 + 1
    scores = {'player': 0, 'computer': 0, 'tie': 0}
    round_number = 0

    print(f"\nStarting best-of-{n}. First to {wins_needed} wins.\n")

    while scores['player'] < wins_needed and scores['computer'] < wins_needed:
        round_number += 1
        print(f"Round {round_number}:")
        result, player_choice, computer_choice = play_round()
        if result == 'quit':
            print("You quit the match.")
            break
        scores[result] += 1
        print(f"You: {player_choice}  |  Computer: {computer_choice}  ->  {result.upper()}\n")
        print(f"Score => You: {scores['player']}  Computer: {scores['computer']}  Ties: {scores['tie']}\n")

    if scores['player'] > scores['computer']:
        return "player"
    if scores['computer'] > scores['player']:
        return "computer"
    return "incomplete"  # user quit or interrupted


def main():
    print("Welcome to Rock–Paper–Scissors!")
    print("Type 'b' for best-of series, or press Enter to play single rounds.")
    mode = input("Mode (b for best-of, any other key for single rounds): ").strip().lower()

    if mode == 'b':
        try:
            n_str = input("Enter an odd number for best-of (e.g. 3, 5, 7): ").strip()
            n = int(n_str)
            outcome = play_of_best(n)
            if outcome == 'player':
                print("🎉 You won the best-of series!")
            elif outcome == 'computer':
                print("😢 Computer won the best-of series.")
            else:
                print("Series ended early.")
        except ValueError:
            print("Invalid number. Please run again and provide a positive odd integer.")
    else:
        print("\nPlaying single rounds. Press 'q' to quit at any time.\n")
        player_score = 0
        computer_score = 0
        ties = 0
        round_no = 0
        while True:
            round_no += 1
            print(f"Round {round_no}:")
            result, player_choice, computer_choice = play_round()
            if result == 'quit':
                print("Thanks for playing! Final score:")
                print(f"You: {player_score}  Computer: {computer_score}  Ties: {ties}")
                break
            if result == 'player':
                player_score += 1
            elif result == 'computer':
                computer_score += 1
            else:
                ties += 1
            print(f"You: {player_choice}  |  Computer: {computer_choice}  ->  {result.upper()}")
            print(f"Score => You: {player_score}  Computer: {computer_score}  Ties: {ties}\n")


if __name__ == '__main__':
    main()