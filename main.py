from platform import java_ver
from tkinter import *
from tkinter import messagebox
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
import random

def generate_pass():

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = 6
    nr_symbols = 6
    nr_numbers = 6

    password_letters=[random.choice(letters) for _ in range(nr_letters)]
    password_symbols=[random.choice(numbers) for _ in range(nr_letters)]
    password_numbers=[random.choice(symbols) for _ in range(nr_letters)]

    password=password_letters+password_numbers+password_symbols

    random.shuffle(password)

    my_pass="".join(password)

    password_input.insert(0,my_pass)
    pyperclip.copy(my_pass)

# ----------------------------  FIND EMAIL    -------------------------------#

def find_email():
    website=web_input.get()
    try:
        with open("data.json") as data_file:
            data=json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="error",message="file is not found")
    else:
            if website in data:
                email=data[website]["Email"]
                password=data[website]["password"]

                messagebox.showinfo(title=website,message=f"Email :{email}\n password :{password}")
            else:
                messagebox.showinfo(title="error",message=f"no details for {website} exist")

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
        website_data=web_input.get()
        username_data=username_input.get()
        password_data=password_input.get()
        new_data={
            website_data:{
            "Email":username_data,
            "password":password_data
        }
        }

        if len(website_data)==0 or len(password_data)==0 :
            messagebox.showinfo("Oops",message="Please dont left any field empty!!")
        else:
            try:
                 with open("data.json","r") as data_file:
                    data=json.load(data_file)
            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    json.dump(new_data,data_file,indent=4)
            else:
                data.update(new_data)

                with open("data.json", "w") as data_file:
                   json.dump(data,data_file,indent=4)

            finally:
                 web_input.delete(0, END)
                 username_input.delete(0,END)
                 password_input.delete(0,END)
                 web_input.focus()

# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Password Manager")
window.config(padx=20,pady=20)

canvas=Canvas(width=200,height=200)
lock_img=PhotoImage(file="logo.png")
canvas.create_image(100,100,image=lock_img)
canvas.grid(row=0,column=1)

#Labels

website=Label(text="Website :")
website.grid(row=1,column=0)
user_name=Label(text="Email/Username :")
user_name.grid(row=2,column=0)
password=Label(text="Password :")
password.grid(row=3,column=0)

#input fields

web_input=Entry(width=35)
web_input.grid(row=1,column=1)
web_input.focus()
username_input=Entry(width=35)
username_input.grid(row=2,column=1)
password_input=Entry(width=35)
password_input.grid(row=3, column=1)

button=Button(text="Generate Password",width=14,height=1,command=generate_pass)
button.grid(row=3,column=2)
button1=Button(text="Add",width=20,command=save)
button1.grid(row=8,column=1,)
button2=Button(text="Search",width=14,height=1,command=find_email)
button2.grid(row=1,column=2)

window.mainloop()