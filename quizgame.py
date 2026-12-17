# tkinter quiz game
# it's a beginner-level game that practices gui development, functions, lists, conditions, and widgets
#to start, play the quiz, the player answers multiple choice questions and gets a score at the end of the game
import tkinter as tk
root = tk.Tk()
root.title("Quiz Game")
root.geometry("400x400")
# questions and answers
q1 = ["What is the capital of France?", 
      "what is the biggest planet in our solar system?", 
      "What is the smallest country in the world?"
      , "what is the the first color of the rainbow?", 
      "what is the largest ocean in the world?", 
      "what is the biggest animal in the world?", 
      "what is the last color in the rainbow?"]
a1 = ["Paris", "Jupiter", "Vatican City", "Red", "Pacific Ocean", "Blue Whale", "Violet"]
options = [["paris", "london", "berlin", "madrid"], 
           ["mars", "jupiter", "saturn", "venus"], 
           ["vatican city", "monaco", "nauru", "tuvalu"], 
           ["red", "orange", "yellow", "green"], 
           ["pacific ocean", "atlantic ocean", "indian ocean", "arctic ocean"],
           ["blue whale", "elephant", "giraffe", "hippopotamus"],
           ["violet", "indigo", "blue", "green"]]
# label widget is used to display text and entry widget is to enter single line text input
root.mainloop()
# mainloop is used to keep the window run continuously.

