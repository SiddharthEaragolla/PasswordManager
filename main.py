from tkinter import *
from tkinter import messagebox
from random import randint,choice,shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def generate_pass():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']



    pass_let = [choice(letters) for _ in range(randint(8, 10)) ]
    pass_sym = [choice(symbols) for _ in range(randint(2, 4)) ]
    pass_num = [choice(numbers) for _ in range(randint(2, 4)) ]

    password_list = pass_let + pass_sym+ pass_num

    shuffle(password_list)

    password = "".join(password_list)
    pass_entry.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_data():
    website_val = web_entry.get()
    user_val = user_entry.get()
    pass_val = pass_entry.get()


    if len(website_val) == 0 or len(pass_val) == 0 or len(user_val) == 0:
        messagebox.showinfo(title="oops", message=f"Please don't leave any fields empty!")
    else:
        is_ok = messagebox.askokcancel(title=website_val,message=f"These are the details entered: \nEmail: {user_val} "
                                                  f"\nPassword: {pass_val} \n Is it ok to save?")

        if is_ok:
             with open("data.txt", "a") as file:
                file.write(website_val + " | " + user_val + " | " + pass_val + "\n")
                web_entry.delete(0, END)
                pass_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #
#window setup
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

#canvas setup
canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100,100, image=logo_img)
canvas.grid(row=0, column=1)

#website text entry
web_text = Label(text="Website:")
web_text.grid(row=1, column=0)
web_entry = Entry(width=38)
web_entry.grid(row=1, column=1, columnspan=2)

#Email/Username:
user_text = Label(text="Email/UserName:")
user_text.grid(row=2, column=0)
user_entry = Entry(width=38)
user_entry.insert(0,"siddearagolla25@gmail.com")
user_entry.grid(row=2, column=1,columnspan=2)

#Password:
pass_text = Label(text="Password:")
pass_text.grid(row=3, column=0)
pass_entry = Entry(width=21)
pass_entry.grid(row=3, column=1)
pass_button = Button(text="Generate Password", command=generate_pass)
pass_button.grid(row=3, column=2)

#add
add_button = Button(text="Add",width=36,command=add_data)
add_button.grid(row=4,column=1,columnspan=2)


#end of mainloop
window.mainloop()


