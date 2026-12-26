# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build a complete Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description

Create the initial word, guessed-letter state, and incorrect-attempt limit for a game of Hangman.

#### Requirements

Completed program should:

- Randomly select a word from a predefined list.
- Represent the word as underscores for letters that have not been guessed.
- Start with a set number of incorrect attempts remaining.
- Display the current word progress before each guess.

### 🛠️ Process Player Guesses

#### Description

Allow the player to enter letter guesses and update the game state after each guess.

#### Requirements

Completed program should:

- Accept one letter at a time as user input.
- Reveal every occurrence of a correctly guessed letter.
- Decrease the remaining attempts after an incorrect guess.
- Prevent already-guessed letters from being counted as additional incorrect guesses.
- Display a clear message after each guess.

### 🛠️ Finish the Game

#### Description

End the game when the player guesses the word or runs out of attempts.

#### Requirements

Completed program should:

- Display a win message when all letters have been guessed.
- Display a lose message and reveal the hidden word when attempts run out.
- Stop accepting guesses once the game ends.
