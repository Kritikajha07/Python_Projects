from tkinter import *

window=Tk()

window.title("My first GUI program")
window.minsize(width=500,height=300)
window.config(padx=20,pady=20)  # to add padding to the window. padding meand to add extra space to the window.
# padx is for the x axis means horizontal and pady means for the y axis means vertical

# Label :- to display text on the screen use .pack()
my_label=Label(text="I am a label",font=("Ariel",24,"bold"))
my_label.place(x=0,y=0)
my_label.grid(row=0,column=2)

 
#  to update the previous label text we can use config()
my_label["text"]="new text"
my_label.config(text="new text")


# button

def button_click():
    my_label.config(text="Button got clicked")

# button=Button(text="click me ",command=button_click)
# button.grid(row=0,column=0)

# you cant use grid and pack at the same time in tkinter. You have to use one of them.  if you use both you'll get an error

# Entry 

input=Entry(width=10)
input.grid(row=3,column=4)
print(input.get())

def entry_point():
    my_label.config(text=input.get())

button1=Button(text="click on me",command=entry_point)
button1.grid(row=2,column=2)


button=Button(text="click me ",command=button_click)
button.grid(row=1,column=3)

window.mainloop()