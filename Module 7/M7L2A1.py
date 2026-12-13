from tkinter import *
wid=Tk()
wid.geometry('250x300')
wid.title('Number Pad')
num=[[1,2,3],[4,5,6],[7,8,9], ['*',0,'#']]
for i in range(0,4):
    wid.columnconfigure(i,weight=1,minsize=75)
    wid.rowconfigure(i,weight=1,minsize=75)
    for j in range (0,3):
        green=Frame(master=wid,relief=SUNKEN,borderwidth=1)
        green.grid(row=i,column=j)
        lbl=Label(master=green,text=num[i][j],bg='white')
        lbl.pack(padx=3,pady=3)
wid.mainloop()