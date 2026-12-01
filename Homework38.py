#import necessary libraries
from tkinter import *
from datetime import date

#Create window 
root = Tk()
root.title('Login app')
root.geometry('400x400')

#Creat a frame to organize elements better
frame = Frame(master=root, height=200, width=360, bg="#d0efff")

#Add widgets 
#Add label
lbl1 = Label(frame, text = "Full name", bg="#3895D3", fg="white", width=12)
lbl2 = Label(frame, text = "Birth month", bg="#3895D3", fg='white', width=12)
lbl3 = Label(frame, text = "Birth day", bg="#3895D3", fg='white', width=12)
lbl4 = Label(frame, text = "Birth year", bg="#3895D3", fg='white', width=12)

#Use Entry Widget to create a text box for user to enter details
name_entry = Entry(frame)
month_entry = Entry(frame)
date_entry = Entry(frame)
year_entry = Entry(frame)

#Function to display the message
def display():
    name = name_entry.get()
    greet = "Hey "+name
    message = "\nWelcome to your new account!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

#Textbox display to message
textbox = Text(bg="#BEBEBE", fg="#000000")

#Add button. When pressed, it will display the message
btn = Button(text = "Create account", command=display, bg="red")

#Arrange all widgets
frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
name_entry.place(x=150, y=20)
lbl2.place(x=20, y=80)
month_entry.place(x=150, y=80)
date_entry.place(x=150, y=140)
lbl3.place(x=20, y=140)
btn.place(x=130, y=210)
textbox.place(y=250)

print(f"Your name is {name_entry.place} and your birthdate is {month_entry.get()}/{date_entry.get()}, putting your age at:  {year_entry}")

#Start the GUI event loop
root.mainloop()