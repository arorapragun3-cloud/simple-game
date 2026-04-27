import random

def get_computer_choice():
    return random.choice(["stone", "paper", "scissors"])

def decide_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

def play_round():
    user = input("Enter stone, paper, or scissors: ").lower()
    
    if user not in ["stone", "paper", "scissors"]:
        print("Invalid input!")
        return None
    
    computer = get_computer_choice()
    
    print("Computer chose:", computer)
    
    return decide_winner(user, computer)

def game():
    user_score = 0
    computer_score = 0
    
    rounds = int(input("Enter number of rounds: "))
    
    for i in range(rounds):
        print(f"\nRound {i+1}")
        result = play_round()
        
        if result == "user":
            print("You win this round!")
            user_score += 1
        elif result == "computer":
            print("Computer wins this round!")
            computer_score += 1
        elif result == "tie":
            print("It's a tie!")
    
    print("\nFinal Score:")
    print("You:", user_score)
    print("Computer:", computer_score)
    
    if user_score > computer_score:
        print("🎉 You are the overall winner!")
    elif user_score < computer_score:
        print("💻 Computer wins overall!")
    else:
        print("🤝 Match Draw!")

def menu():
    while True:
        print("\n===== GAME MENU =====")
        print("1. Play Stone-Paper-Scissors")
        print("2. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            game()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

menu()