from tkinter import *
from tkinter import messagebox
def show_selection():
    selected_food = var.get()
    if selected_food:
        messagebox.showinfo("Pilihan Makanan", f"Anda memilih: {selected_food}")
    else:
        messagebox.showwarning("Peringatan", "Silakan pilih makanan!")
root = Tk()
root.title("Pilihan Makanan")
root.geometry("400x300")
var = StringVar(value="Nasi Goreng")
label = Label(root, text="Pilih jenis makanan:")
label.place(x=20, y=20)
radiobutton1 = Radiobutton(root, text="Nasi Goreng", variable=var, value="Nasi Goreng")
radiobutton1.place(x=20, y=50)
radiobutton2 = Radiobutton(root, text="Sate", variable=var, value="Sate")
radiobutton2.place(x=20, y=80)
radiobutton3 = Radiobutton(root, text="Rendang", variable=var, value="Rendang")
radiobutton3.place(x=20, y=110)
radiobutton4 = Radiobutton(root, text="Pasta", variable=var, value="Pasta")
radiobutton4.place(x=20, y=140)
button = Button(root, text="Tampilkan Pilihan", command=show_selection)
button.place(x=20, y=180)
root.mainloop()