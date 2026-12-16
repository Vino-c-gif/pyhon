
from tkinter import *

def nilai(nilaiyangdidapat):
    ukuran = int(nilaiyangdidapat)
    run.config(font=("Arial", ukuran))

root = Tk()
root.geometry("300x150")
root.title("Slider Horizontal")

# Membuat Label
run = Label(root, text="pino el maji", font=("Arial", 14))
run.place(x=20, y=15)

# Membuat Slider
scale = Scale(
    root,
    from_=1,
    to=100,
    orient=HORIZONTAL,
    command=nilai,
    width=10
)
scale.place(x=20, y=40)

root.mainloop()
