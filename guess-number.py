import random
import tkinter as tk

window = tk.Tk()
window.title("Guess Number")
window.geometry("500x350")
window.config(bg = "gray")

title = tk.Label(window, 
                text="Guess a number beetwen 1 & 6",
                font=("", 20, "bold"),
                #bg="#514739",
                fg="#CB9340")
title.pack(pady=20, padx=20)

input_number = tk.Entry(window, font=("", 18))
input_number.pack(pady=30)

result_lable = tk.Label(window,
                text="",
                font=("", 20, "bold"),
                bg="gray",fg="#000000")
result_lable.pack(pady=10)

py_number = random.randint(1, 6)

def number():
    try:
        guess = int(input_number.get())
        if 1 <= guess <= 6:
            if guess == py_number:
                result_lable.config(text="Guessed Right🎉", fg="#8BDC89")
            else:
                result_lable.config(text=f"❌\nGame over!\nright number is: {py_number}",
                                    fg="#845151")
        else:
            result_lable.config(text="The number should beetwen 1&6", fg="orange")
    except ValueError:
        result_lable.config(text="Please enter a ALLOWED NUMBER!")  
        
        
button = tk.Button(window, text="SUBMIT", bg="gray", fg="black", command=number)
button.pack(pady=30)

window.mainloop()