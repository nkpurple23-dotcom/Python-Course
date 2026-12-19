from tkinter import *
from tkinter import messagebox
root=Tk()
root.geometry('200x200')
def msg():
    messagebox.showwarning("Alert","Stop! Virus Found")
button=Button(text="Scan for virus",command=msg)
button.place(x=40,y=70)
root.mainloop()