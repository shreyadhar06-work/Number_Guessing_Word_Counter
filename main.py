from guessing_game import play_guessing_game
from word_counter import analyze_text_file


def main():
    while True:
        print("========================================")
        print("   NUMBER GUESSING GAME & WORD COUNTER  ")
        print("========================================")
        print("1. Play Number Guessing Game")
        print("2. Run File-Based Word Counter")
        print("3. Exit")

        choice = input("\nSelect an option (1-3): ").strip()

        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            analyze_text_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.\n")


main()
