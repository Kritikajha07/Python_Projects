from tkinter import *

window=Tk()

window.title("Mile to Kilometer Converter")
window.minsize(width=300,height=200)
window.config(padx=30,pady=30)  


my_label=Label(text="Miles",font=("Ariel",10,"bold"))
my_label.place(x=0,y=0)
my_label.grid(row=0,column=2)

my_label["text"]="Miles"
my_label.config(text="Miles")

my_label1=Label(text="is equal to",font=("Ariel",10,"bold"))
my_label1.grid(row=1,column=0)

my_label2=Label(text="Kilometers",font=("Ariel",10,"bold"))
my_label2.grid(row=1,column=2)

my_label3=Label(text="0",font=("Ariel",10,"bold"))
my_label3.grid(row=1,column=1)

def button_click():
    my_label.config(text="Button got clicked")

def Calculate():
    kilometer = float(input.get()) * 1.609
    my_label3.config(text=f"{kilometer} ")

input=Entry(width=10)
input.grid(row=0,column=1)
print(input.get())

def entry_point():
    my_label.config(text=input.get())

Calculate_button=Button(text="Calculate",command=Calculate)
Calculate_button.grid(row=2,column=1)

window.mainloop()
