from tkinter import *
from tkinter import messagebox
window=Tk()
window.title("virus detected")
window.geometry("500x400")
def fun():
    messagebox.showwarning("Alert","Stop! Virus detected")
btn=Button(text="scan for virus",command=fun,fg="yellow")
btn.pack()
window.mainloop()
