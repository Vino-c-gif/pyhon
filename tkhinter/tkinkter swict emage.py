
from tkinter import *
from PIL import Image, ImageTk

def on_button_click():
    print("Tombol dengan gambar diklik")
    button.config(image=image_on)

root = Tk()
root.geometry("550x300")

image_off = ImageTk.PhotoImage(Image.open("btn 1.jpeg"))
image_on = ImageTk.PhotoImage(Image.open("btn 2.jpeg"))

button = Button(
    root,
    image=image_off,
    command=on_button_click,
    bd=0
)

button.place(x=10, y=10)

root.mainloop()
