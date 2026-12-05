from tkinter import *
from datetime import date
root=Tk()
root.title('Widgets')
root.geometry('500x500')
lbl=Label(text="Hey There!", fg='white', bg='green', height=1, width=100)
lbl_name=Label(text="What's your name? ", fg='white', bg='green', height=2, width=100)
wid=Entry()
text_box=Text(height=3)
def display():
    global message
    name=wid.get()
    message="Welcome to Widgets "
    greet="Hello "+name+" \n"
    text_box.insert(END, greet)
    text_box.insert(END,message)
    text_box.insert(END, date.today())
btn=Button(text='Begin', command=display)
lbl.pack()
lbl_name.pack()
wid.pack()
btn.pack()
text_box.pack()
root.mainloop()