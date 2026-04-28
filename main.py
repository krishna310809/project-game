import game_logic

while True:
    print("\n--- GAME MENU ---")
    print("1. Play")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        user = input("Enter stone/paper/scissors: ").lower()
        comp = game_logic.get_computer_choice()

        print("Computer:", comp)
        print("Result:", game_logic.decide_winner(user, comp))

    elif choice == "2":
        break

    else:
        print("Invalid choice")