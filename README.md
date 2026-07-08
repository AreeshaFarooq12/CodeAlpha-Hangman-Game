# Hangman Game

## CodeAlpha Python Programming Internship Project

This project was developed as part of the **CodeAlpha Python Programming Internship Program**.

## Project Description

Hangman is a simple console-based word guessing game developed using Python. In this game, the player tries to guess a hidden word by entering one letter at a time.

The game randomly selects a word from a predefined list of words. The player has a maximum of **6 incorrect attempts** to guess the word correctly. If the player successfully guesses all letters before using all attempts, the player wins the game. Otherwise, the game ends and the correct word is displayed.

This project demonstrates the use of Python fundamentals such as loops, conditions, lists, strings, user input handling, and the random module.

---

## Features

* Random word selection from a predefined list
* Letter-by-letter word guessing
* Maximum of 6 incorrect attempts
* Input validation for incorrect entries
* Detection of repeated guesses
* Win and lose conditions
* User-friendly console interface
* Beginner-friendly implementation

---

## Technologies Used

* Python 3
* Random Module
* VS Code

---

## Concepts Used

* Variables
* Lists
* Loops (`while`, `for`)
* Conditional Statements (`if-else`)
* Functions
* String Manipulation
* User Input Handling
* Random Module

---

## Project Structure

```text
Hangman_Game/
│
├── hangman.py
├── README.md
└── screenshots/
    ├── output1.png
    └── output2.png
```

---

## How to Run the Project

### Step 1:

Open the project folder in Visual Studio Code.

### Step 2:

Open the terminal in VS Code.

### Step 3:

Run the following command:

```bash
python hangman.py
```

---

## Sample Output

```text
===== HANGMAN GAME =====

Guess the word one letter at a time.
You have 6 wrong attempts.

Word: _ _ _ _ _ _

Enter a letter: p
Correct Guess!

Word: p _ _ _ _ _
```

---

## Example Winning Output

```text
Word: p y t h o n

Congratulations!
You guessed the word successfully.
```

---

## Example Losing Output

```text
Game Over!
The correct word was: python
```

---

## Learning Outcomes

This project helped in learning:

* Python programming fundamentals
* Problem solving techniques
* Loops and conditional statements
* String operations
* Working with lists
* User interaction in console applications
* Random module implementation

---

## Future Improvements

The following features can be added in future versions:

* Difficulty levels (Easy, Medium, Hard)
* Larger word database
* Score system
* Graphical User Interface (GUI)
* Multiplayer mode

---

## Author

**Your Name**

Python Programming Intern

---

## Internship Details

* **Company:** CodeAlpha
* **Domain:** Python Programming
* **Project:** Hangman Game
* **Language:** Python
* **Development Environment:** Visual Studio Code

---

## License

This project was created for educational and internship purposes as part of the CodeAlpha Python Programming Internship Program.
