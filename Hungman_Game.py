import random

def hangman():
    # word list
    words = ["mango", "apple", "orange", "grapes", "papaya"]
    word = random.choice(words)  
    guessed = ["_"] * len(word)  
    attempts = 6  
    used_letters = []  

    print("Welcome to Hangman!")
    print("Guess the Fruit:")
    print(" ".join(guessed))

    while attempts > 0 and "_" in guessed:
        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in used_letters:
            print("You already guessed that letter!")
            continue

        used_letters.append(guess)

        if guess in word:
            print(f"Good job! {guess} is in the word.")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! {guess} is not in the word. Attempts left: {attempts}")

        print(" ".join(guessed))
        print("Used letters:", ", ".join(used_letters))

    if "_" not in guessed:
        print("\n Congratulations! You guessed the Fruit:", word)
    else:
        print("\n Game Over! The fruit was:", word)

hangman()
