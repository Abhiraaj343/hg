from tkinter import *
window=Tk()
window.title("Event handler")
window.geometry("200x200")
def handle_key_press(event):
    print(event.char)
window.bind("<Key>",handle_key_press)

but=Button(text="Click me!")
but.pack()
def handle_click(event):
    print("the button was clicked!")
but.bind("<Button-1>",handle_click)
window.mainloop()