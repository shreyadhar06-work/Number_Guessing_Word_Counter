import random

def play_guessing_game():
    print("\n--- Number guessing game--")
    print("Choose Difficulty")
    print("1. easy (1 to 50, 10 attempts)")
    print("2. medium (1 to 100, 7 attempts)")
    print("3. Hard (1 to 200, 5 attempts)")

    choice = input("Enter difficulty (1-3):").strip()

    if choice == "1":
        max_num, max_attempts, base_score = 50 , 10 , 100

    elif choice == "3":
        max_num ,max_attempts, base_score = 200, 5, 300 

    else:
        max_num, max_attempts , base_score = 100, 7 ,200 

    secret_number= random.randint(1,max_num)
    attempts = 0

    print(f"\n I have picked a number between 1 and {max_num}.")
    print(f" You have {max_attempts} attempts to guess it\n")

    while attempts< max_attempts :
        user_input = input (f"Attempt{attempts+1}/{max_attempts}- Enter your Guess: ").strip()

        if not user_input.isdigit():
            print("Invalid Input. Please enter a positive whole number.\n")
            continue

        guess = int(user_input)
        attempts +=1

        if guess< secret_number :
            print("Too low! Try a higher number !")

        elif guess> secret_number :
            print("Too High! Try a lower Number !")

        else:
            penalty_per_try = base_score // max_attempts
            score  = max(10, base_score - ((attempts-1)*penalty_per_try))
            print(f" Congratulation! You guess{secret_number} in {attempts} attempt(s).")
            print(f" your score : {score} points\n")
            return


    print(f"Game Over ! You Used all {max_attempts} attempts.")
    print(f" The correct Number Was {secret_number}. Score: 0 Points\n")
    




        

