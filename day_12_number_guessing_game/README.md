# Day 12 – Number Guessing Game

This is a Python project built as part of Day 12 from Angela Yu's 100 Days of Code course.  
The game allows the player to guess a number between 1 and 100. The computer gives hints ("Too High" or "Too Low") and counts remaining attempts.

## 🧠 Concepts Practiced
- Global constants
- If/else logic
- Random number generation
- While loops

## 💡 How It Works
- The computer randomly selects a number between 1 and 100.
- The player chooses a difficulty level: 'easy' (10 attempts) or 'hard' (5 attempts).
- After each guess, the program provides feedback:
  - "Too high" if the guess is above the target.
  - "Too low" if the guess is below the target.
- The game continues until the user guesses the number or runs out of attempts.

## 🖥️ Example Output
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
Choose a difficulty. Type 'easy' or 'hard': hard
You have 5 attempts remaining to guess the number.
Make a guess: 50
Too high.
Guess again.
You have 4 attempts remaining to guess the number.
Make a guess: 30
Too low.
Guess again.
You have 3 attempts remaining to guess the number.
Make a guess: 42
Too high.
Guess again.
You have 2 attempts remaining to guess the number.
Make a guess: 36
You got it! The answer was 36.
