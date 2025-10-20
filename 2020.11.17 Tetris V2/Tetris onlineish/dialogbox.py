import tkinter as tk
from tkinter import simpledialog

window = tk.Tk()

def tkinput():   
    answer = simpledialog.askstring("Input", "What is your first name?")
    print(answer)
    if (answer is not None) and (len(answer)<14):
        return answer
    else:
        while not ((answer is not None) and (len(answer)<14)):
            answer = simpledialog.askstring("Input", "What is your first name?")
            print(answer)
        return answer
