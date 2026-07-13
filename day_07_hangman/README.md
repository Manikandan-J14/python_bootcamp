# Day 7 – Hangman Game (Modular Version)

This is a Python implementation of the classic Hangman game, built using modular code and ASCII visuals. The player guesses letters to uncover a hidden word before running out of lives.

---

### 🧠 Concepts Practiced:
- Importing custom modules (hangman_words, hangman_art)
- Managing game state using lists and variables
- Using loops and conditionals to control flow
- List manipulation and string comparison
- Displaying ASCII visuals to improve user experience

---

### 🐍 Example Output:
Welcome to Hangman!  
_ _ _ _ _  
Guess a letter:  
> a  
Good guess!  
_ a _ _ _  
...  
😵 You lose! The word was "apple".

---

### 💡 Notes:
- Code was split across three files for readability and reuse:
  - main.py – game logic
  - hangman_words.py – word list
  - hangman_art.py – ASCII art for stages
- This was the first experience writing modular Python code

---

### 📁 Files in This Project:
- main.py
- hangman_words.py
- hangman_art.py
