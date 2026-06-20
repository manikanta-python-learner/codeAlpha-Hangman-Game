import random

words = ["python", "apple", "india", "computer", "bat", "cat", "programming"]

word = random.choice(words)

guessed_letters = []
attempts = 6

print("=" * 40)
print("        HANGMAN GAME")
print("=" * 40)
print("Guess the word one letter at a time.")
print("You have 6 wrong attempts.")
print("=" * 40)

while attempts > 0:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word!")
        print("Word:", word)
        break

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1:
        print("⚠️ Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct Guess!")
    else:
        attempts -= 1
        print("❌ Wrong Guess!")
        print("Attempts Left:", attempts)

if attempts == 0:
    print("\n😢 Game Over!")
    print("The word was:", word)

print("\nThank you for playing Hangman!")