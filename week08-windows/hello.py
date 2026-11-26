from tkinter import Tk, Button, Label, Entry

def on_click():
    name = entry.get()
    message = "Hello " + name + "!"
    label.config(text=message)

window = Tk()
window.geometry("400x300")
window.title("Hello")

button = Button(window, text="Click Me", command=on_click)
button.grid(row=1, column=0)

label = Label(window, text="Type your name")
label.grid(row=2, column=0)

entry = Entry(window)
entry.grid(row=0, column=0)

window.mainloop()