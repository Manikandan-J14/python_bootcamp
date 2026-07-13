# Day 17 – Quiz Game using OOP

This project is a console-based quiz game that uses Object-Oriented Programming to manage questions and scoring. The questions are imported from a separate file as a list of dictionaries and used to dynamically build the quiz.

## What I Learned

- Using OOP to build modular quiz logic
- Creating and managing class instances across multiple files
- Using lists of dictionaries for structured data
- Keeping track of user score
- Separating logic from data for better maintainability

## Project Structure

- main.py – The main file that runs the game
- question_model.py – Contains the Question class
- quiz_brain.py – Contains the QuizBrain class
- data.py – Contains the question bank in the form of a list of dictionaries

## ⚙️ Features

- Loads questions dynamically from the question bank
- Displays current question number and text
- Tracks and displays user score
- Ends game when questions are over
- Got data.py from a JSON file
  

## Example Output
Q.1: A slug's blood is green. (True/False)? true
You got it right!
The correct answer was: True.
Your current score is: 1/1

Q.2: The loudest animal is the African Elephant. (True/False)? false
You got it right!
The correct answer was: False.
Your current score is: 2/2

...
You've completed the quiz.
Your final score was: 12/12
## 🧠 Concepts Used

- Classes and methods
- Object-oriented design to break logic into components
- Lists, dictionaries, and loops
- Input validation and response feedback

## ✅ Future Ideas

- Add difficulty levels or categories

