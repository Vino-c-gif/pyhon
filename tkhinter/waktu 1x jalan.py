from tkinter import *
root =Tk()
root.title("Window Utama")
root.geometry("300x200")

from datetime import datetime
waktu_sekarang = datetime.now()
waktu = waktu_sekarang.strftime('%H:%M:%S')
label1 = Label(root,text=f"Waktu saat ini : {waktu}")
label1.place(x=100,y=50)

root.mainloop()
