from tkinter import*
root=Tk()
root.title("Contoh Tkinter") #Judul tkinter
root.geometry("600x300")

#pengatur input halaman
def proses():
    ambildata1=input1.get()
    text1.config(text=ambildata1,font=("arial",100,"bold"))
click = Button(root,text="Medium",font=("arial",10,"bold"),command=proses)
click.place(x=90,y=90)
text1 = Label(root,text="")
text1.place(x=80,y=125)

#buton 2
def proses2():
    ambildata2=input1.get()
    text1.config(text=ambildata2,font=("arial",50,"bold"))
click1 = Button(root,text="Small",font=("arial",10,"bold"),command=proses2)
click1.place(x=20,y=90)
text1 = Label(root,text="")
text1.place(x=80,y=125)

#buton 3
def proses3():
    ambildata3=input1.get()
    text1.config(text=ambildata3,font=("arial",150,"bold"))
click2 = Button(root,text="Large",font=("arial",10,"bold"),command=proses3)
click2.place(x=180,y=90)
text1 = Label(root,text="")
text1.place(x=80,y=125)



input1=Entry(root,font=("arial",10,"bold")) #input 1 baris
input1.place(x=65,y=60)
root.mainloop()