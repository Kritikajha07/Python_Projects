import tkinter as tk
from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip            #used for copying the generated password to clipboard
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    pass_letters= [choice(letters) for _ in range(randint(8, 10))]
    pass_symbols= [choice(symbols) for _ in range(randint(2, 4))]
    pass_numbers= [choice(numbers) for _ in range(randint(2, 4))]

    pass_list= pass_letters + pass_symbols + pass_numbers
    shuffle(pass_list)

    password= "".join(pass_list)
    entry_pass.delete(0, tk.END)
    entry_pass.insert(0, password)
    pyperclip.copy(password)   

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website=entry_web.get()
    email=entry_user.get()
    password=entry_pass.get()
    new_data={website:
                    {
                    "email":email,
                    "password":password,
                    }
            }
    
    if len(website)==0  or len(password)==0:
        messagebox.showinfo(title="Oops", message="Please don't leave any fields empty!")
    else:
        try:
            with open("Day-29-Password_Manager/data.json", "r") as data_file:
                #Reading old data
                data = json.load(data_file)
        except FileNotFoundError:
            with open("Day-29-Password_Manager/data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            #Updating old data with new data
            data.update(new_data)

            with open("Day-29-Password_Manager/data.json", "w") as data_file:
                #Saving updated data
                json.dump(data, data_file, indent=4)
        finally:
            entry_web.delete(0, END)
            entry_pass.delete(0, END)

# ---------------------------- FIND PASSWORD ------------------------------- #

def find_password():
    website=entry_web.get()
    try:
        with open("Day-29-Password_Manager/data.json") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data File Found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Error", message=f"No details for {website} exists.")    


# ---------------------------- UI SETUP ------------------------------- #

root=tk.Tk()
root.title("Password Manager")
root.config(padx=50, pady=50)

canvas=tk.Canvas(root, width=200, height=200)
img = tk.PhotoImage(file="Day-29-Password_Manager/logo.png")
canvas.create_image(100, 100, image=img)
canvas.grid(row=0, column=1)


#Labels

label_web=tk.Label(root, text="Website:")
label_web.grid(row=1,column=0)

label_user=tk.Label(root, text="Email/Username:")
label_user.grid(row=2,column=0)

label_pass=tk.Label(root, text="Password:")
label_pass.grid(row=3,column=0)

#Entries

entry_web=tk.Entry(root, width=21)
entry_web.grid(row=1,column=1,sticky="EW")
entry_web.focus()

entry_user=tk.Entry(root, width=35)
entry_user.grid(row=2,column=1,columnspan=2,sticky="EW")
entry_user.insert(0,"kritika123@gmail.com")

entry_pass=tk.Entry(root, width=21)
entry_pass.grid(row=3,column=1,sticky="EW")         #used sticky to align the password entry box 


#Buttons

button_search=tk.Button(root,text="Search", width=13, command=find_password)
button_search.grid(row=1,column=2)

button_pass=tk.Button(root, text="Generate Password",command=generate_password)
button_pass.grid(row=3,column=2)

button_add=tk.Button(root,text="Add", width=36, command=save)
button_add.grid(row=4,column=1,columnspan=2)

root.mainloop()