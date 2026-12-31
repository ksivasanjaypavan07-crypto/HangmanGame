import random
words = ["developer", "android", "laptop", "code", "python"]
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6
print("===========================")
print("Welcome to Hangman Game!")
print("===========================")
while wrong_guesses < max_wrong:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)
    print("Wrong guesses:", wrong_guesses)
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break
    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
else:
    print("\nGame Over!")
    print("The correct word is:", word)