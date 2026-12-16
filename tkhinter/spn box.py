from tkinter import*
def nilai():
    print("Nilai Spinbox 1:",spinbox1.get())
    print("Nilai Spinbox 2:",spinbox2.get())
root = Tk()
root.geometry("400x300")
spinbox1 = Spinbox(root,from_=0,to=10)
spinbox1.place(x=50,y=30)
spinbox2 = Spinbox(root,values=("malang","blitar","kediri"))
spinbox2.place(x=50,y=80)
button = Button(root,text="Tampilkan Nilai",command=nilai)
button.place(x=50,y=130)
root.mainloop()