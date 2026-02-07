from tkinter import *
from tkinter import messagebox

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = web_entry.get()
    email = email_entry.get()
    password = pwd_entry.get()

    if website == "" or email == "" or password == "":
        messagebox.showerror("Error", "Please enter all fields")
    else:
        is_ok = messagebox.askokcancel(title=website,message=f"Details entered are:\n Email:{email}\n Password:{password}\n"
                                       f"Is it ok to save?")
        if is_ok:
            with open("data.txt", "a") as data_file:
                data_file.write(f"{website}|{email}|{password}\n")
                web_entry.delete(0, END)
                pwd_entry.delete(0, END)



# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
password_image = PhotoImage(file="logo.png")
canvas.create_image(100,100, image=password_image)
canvas.grid(column=1, row=0)

#Labels
web_label = Label(window, text="Website:")
web_label.grid(column=0, row=1)
email_label = Label(window, text="Email/Username:")
email_label.grid(column=0, row=2)
pwd_label = Label(window, text="Password:")
pwd_label.grid(column=0, row=3)

#Entries
web_entry = Entry(width=35)
web_entry.grid(column=1, row=1,columnspan=2,)
web_entry.focus ()
email_entry = Entry(width=35)
email_entry.grid(column=1, row=2,columnspan=2)
email_entry.insert(0,"vysakh@gmail.com")
pwd_entry = Entry(width=18)
pwd_entry.grid(column=1, row=3)

#Buttons
generate_pwd_button = Button(text="Generate Password")
generate_pwd_button.grid(column=2, row=3)
add_button = Button(width=33,text="Add",command=save)
add_button.grid(column=1, row=4, columnspan=2)




window.mainloop()
