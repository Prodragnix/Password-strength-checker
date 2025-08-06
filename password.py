from tkinter import *
from tkinter import messagebox
screen=Tk()
screen.title('Password Strength Checker')
lbl=Label(screen, text="Enter Password:", font=("Helvetica", 16, "bold"))
entry=Entry()
entryshow=Entry(width=30)
upper=Entry(width=30)
lower=Entry(width=30)
number=Entry(width=30)
special=Entry(width=30)
screen.configure(bg='white')
screen.geometry('500x500')
entryshow.insert(END,'STRENGTH LEVEL')
def strength():
    upper.delete(0,END)
    lower.delete(0,END)
    number.delete(0,END)
    special.delete(0,END)
    entryshow.delete(0,END)
    password=entry.get()
    length=len(password)
    if length>=12:
        screen.configure(bg='dark green')
        entryshow.insert(END,'Your password is very strong.')
        messagebox.showinfo('Password strength checker','Your password is very strong.')
    elif length>=8:
        screen.configure(bg='yellow')
        entryshow.insert(END,'Your password is medium strength.')
        messagebox.showinfo('Password strength checker','Your password is medium strength')
    elif length>=6:
        screen.configure(bg='orange')
        entryshow.insert(END,'Your password is weak.')
        messagebox.showinfo('Password strength checker','Your password is weak.')
    else:
        screen.configure(bg='red')
        entryshow.insert(END,'Your password is very weak.')
        messagebox.showinfo('Password strength checker','Your password is very weak.')
    def contains_number(s):
        return any(char.isdigit() for char in s)
    contains_lower = any(char.islower() for char in password)
    contains_upper = any(char.isupper() for char in password)
    def contains_special_characters(string):
        for char in string:
            if not char.isalnum():
                return True
        return False
    number.insert(END,'NUMBERS:  '+str(contains_number(password)))
    lower.insert(END,'LOWER CASE LETTERS:  '+str(contains_lower))
    upper.insert(END,'UPPER CASE LETTERS: '+str(contains_upper))
    special.insert(END,'SPECIAL CHARACTERS:  '+str(contains_special_characters(password)))

btn=Button(screen,text='Calculate',command=strength)
lbl.pack()
entry.pack(pady=15)
btn.pack()
entryshow.pack(pady=10)
number.pack()
lower.pack()
upper.pack()
special.pack()
screen.mainloop()