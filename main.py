import tkinter as tk
from tkinter import messagebox
import random

# List of words
words = ["PYTHON", "COMPUTER", "PROGRAM", "CODING", "DEVELOPER"]

# Select random word
word = random.choice(words)
guessed_letters = []
lives = 6


def update_display():
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    word_label.config(text=display_word)
    lives_label.config(text=f"Lives Remaining: {lives}")

    if "_" not in display_word:
        messagebox.showinfo("Congratulations", "You Won!")
        root.destroy()


def guess(letter):
    global lives

    if letter in guessed_letters:
        return

    guessed_letters.append(letter)

    if letter not in word:
        lives -= 1

    buttons[letter]["state"] = "disabled"

    update_display()

    if lives == 0:
        messagebox.showerror("Game Over", f"You Lost!\nThe word was {word}")
        root.destroy()


# Main Window
root = tk.Tk()
root.title("Hangman Game")
root.geometry("700x500")
root.configure(bg="#1e1e2f")

# Title
title = tk.Label(
    root,
    text="HANGMAN GAME",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=20)

# Lives Label
lives_label = tk.Label(
    root,
    text="Lives Remaining: 6",
    font=("Arial", 16),
    bg="#1e1e2f",
    fg="yellow"
)
lives_label.pack()

# Word Display
word_label = tk.Label(
    root,
    text="",
    font=("Arial", 28, "bold"),
    bg="#1e1e2f",
    fg="cyan"
)
word_label.pack(pady=30)

# Buttons Frame
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

buttons = {}

row = 0
col = 0

for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    btn = tk.Button(
        frame,
        text=letter,
        width=5,
        height=2,
        font=("Arial", 12, "bold"),
        bg="#4CAF50",
        fg="white",
        command=lambda l=letter: guess(l)
    )

    btn.grid(row=row, column=col, padx=5, pady=5)
    buttons[letter] = btn

    col += 1

    if col == 7:
        col = 0
        row += 1

update_display()

root.mainloop()