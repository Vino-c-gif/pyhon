from time import strftime
from tkinter import *
root =Tk()
root.title("Window Utama")
root.geometry("300x200")
def waktu_new():
    waktu_sekarang = strftime('%H:%M:%S')
    label1.config(text=waktu_sekarang)
    label1.place(x=100,y=50)
    label1.after(1000,waktu_new)
label1 = Label(root,text=f"Waktu saat ini :",fg="red")
waktu_new()
root.mainloop()
