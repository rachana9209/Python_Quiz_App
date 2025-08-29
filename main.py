import tkinter as tk
from tkinter import messagebox

# Questions, options and answers
questions = [
    "What is Python ?",
    "Who Developed Python ?",
    "What is List in Python ?",
    "Which data types are in Python ?",
    "What is Exception in Python ?"
]

options = [
    ["OOP programming language", "Framework", "Scripting Language", "Frontend Language"],
    ["Dennis Ritchie", "James Gosling", "Guido van Rossum", "Bjarne Stroustrup"],
    ["Ordered collection", "Unordered collection", "Immutable collection", "None of these"],
    ["int, float, str, list, tuple, dict, set", "Only int and float", "Only numbers", "None"],
    ["Runtime Error", "Syntax Error", "Warning", "None of these"]
]

answers = ["A", "C", "A", "A", "A"]

# Global variables
q_num = 0
score = 0

# Function to check answer
def check_answer(choice):
    global q_num, score

    if choice == answers[q_num]:
        score += 1
        messagebox.showinfo("Correct ✅", "Well done! That's the right answer.")
    else:
        messagebox.showerror("Wrong ❌", f"Correct Answer: {answers[q_num]}")

    q_num += 1

    if q_num < len(questions):
        load_question()
    else:
        show_result()

# Function to load next question
def load_question():
    question_label.config(text=questions[q_num])
    for i in range(4):
        option_buttons[i].config(text=options[q_num][i], command=lambda c=chr(65+i): check_answer(c))

# Function to show result
def show_result():
    percentage = int((score / len(questions)) * 100)
    result_text = f"Score: {score}/{len(questions)}\nPercentage: {percentage}%"
    if percentage == 100:
        result_text += "\n🏆 Excellent!"
    elif percentage >= 60:
        result_text += "\n👍 Good job!"
    else:
        result_text += "\n😢 Keep practicing!"
    messagebox.showinfo("Quiz Over", result_text)
    root.destroy()

# GUI Setup
root = tk.Tk()
root.title("Python Quiz Game")
root.geometry("500x400")

question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=400, justify="center")
question_label.pack(pady=20)

option_buttons = []
for i in range(4):
    btn = tk.Button(root, text="", font=("Arial", 14), width=30, bg="lightblue")
    btn.pack(pady=5)
    option_buttons.append(btn)

# Load first question
load_question()

root.mainloop()
