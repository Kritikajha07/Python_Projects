#This is a capstone project for the 100 days of code challenge. The goal is to create a flashcard app that helps users learn new words and their meanings. The app will display a word and its definition, and the user can choose to mark it as "known" or "unknown". The app will keep track of the user's progress and show them the words they need to review.
from tkinter import *
import pandas as pd
from random import choice

background_color = "#B1DDC6"
white_color = "#FFFFFF"
current_card={}
to_learn={}


#created the front of the card 

try:
    data = pd.read_csv("Day-31_Flashcard_project/french_words.csv")
except FileNotFoundError:
    original_data = pd.read_csv("Day-31_Flashcard_project/french_words.csv")
    print(original_data)
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")

def next_card():
    global current_card, flip_timer
    root.after_cancel(flip_timer)
    current_card = choice(to_learn)
    canvas.itemconfig(french_word, text="French", fill="black")
    canvas.itemconfig(tr_words, text=current_card["French"], fill="black")
    canvas.itemconfig(bg_img, image=my_image_front)
    flip_timer = root.after(3000, func=flip_card)


#the function to flip the card and show the English translation after 3 seconds
def flip_card():
    canvas.itemconfig(french_word, text="English", fill="white")
    canvas.itemconfig(tr_words, text=current_card["English"], fill="white")
    canvas.itemconfig(bg_img, image=my_image_back)

#creating a function to remove the known words from the list and save the remaining words to a new csv file
def is_known():
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv("Day-31_Flashcard_project/words_to_learn.csv", index=False)
    next_card()

    
root = Tk()
root.title("Flashcard App")
root.config(padx=50, pady=50)

root.config(bg=background_color)

flip_timer = root.after(3000, func=flip_card)


canvas=Canvas(width=800, height=526, bg=background_color, highlightthickness=0)

my_image_front = PhotoImage(file="Day-31_Flashcard_project/card_front.png")
my_image_back = PhotoImage(file="Day-31_Flashcard_project/card_back.png")
canvas.grid(row=0, column=0, columnspan=2)
bg_img = canvas.create_image(400, 263, image=my_image_front)


right_img = PhotoImage(file="Day-31_Flashcard_project/right.png")
button = Button(image=right_img, highlightthickness=0,borderwidth=0,command=is_known)
button.grid(row=1, column=1)

wrong_img = PhotoImage(file="Day-31_Flashcard_project/wrong.png")
button = Button(image=wrong_img, highlightthickness=0,borderwidth=0,command=next_card)
button.grid(row=1, column=0)



french_word = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"))
tr_words = canvas.create_text(400, 263, text="", font=("Ariel", 40, "italic"))


next_card()
root.mainloop()