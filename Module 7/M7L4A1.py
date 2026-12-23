from tkinter import *
from tkinter.filedialog import askopenfilename
from tkinter.filedialog import asksaveasfilename
root=Tk()
root.title('Text Editor')
root.geometry('600x500')
root.columnconfigure(1,weight=1,minsize=75)
root.rowconfigure(0,weight=1,minsize=75)
def open_file():
    file_path=askopenfilename(filetypes=[("Text files","*.txt"),("All files",".")])
    if not file_path:
        return
    txt_edit.delete(1.0,END)
    with open(file_path,"r") as input_file:
        text=input_file.read()
        txt_edit.insert(END,text)
        input_file.close()
    root.title(f'{file_path}')
    def save_file():
        save=asksaveasfilename(defaultextension='txt',filetypes=[("Text files","*.txt"),("All files",".")])
        if not save:
            return
        with open(save,'w') as output_file:
            text=txt_edit.get(1.0,END)
        root.title(f'{save}')    