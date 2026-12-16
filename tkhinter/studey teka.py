from tkinter import*
root=Tk()
root.title("Contoh Tkinter") #Judul tkinter
root.geometry("300x300")

text1=Label(root,text="Lebah Militan Blitar Raya",font=("arial",10,"bold")) #Judul halaman
text1.place(x=70,y=20)
input1=Entry(root,font=("arial",10,"bold")) #input 1 baris
input1.place(x=80,y=60)#pengatur input halaman
def proses():
    ambildata1=input1.get()
    text1.config(text=ambildata1,font=("Brush Script MT Italic",15,"bold"))
click = Button(root,text="font 1",font=("arial",10,"bold"),command=proses)
click.place(x=120,y=90)
text1 = Label(root,text="")
text1.place(x=80,y=125)

#buton 2
def proses2():
    ambildata2=input1.get()
    text1.config(text=ambildata2,font=("Magneto Bold",15,"bold"))
click1 = Button(root,text="font 2",font=("arial",10,"bold"),command=proses2)
click1.place(x=20,y=90)
text1 = Label(root,text="")
text1.place(x=80,y=125)

#buton 3
def proses3():
    ambildata3=input1.get()
    text1.config(text=ambildata3,font=("JOKERMAN",15,"bold"))
click2 = Button(root,text="font 3 ",font=("arial",10,"bold"),command=proses3)
click2.place(x=200,y=90)
text1 = Label(root,text="")
text1.place(x=80,y=125)
root.mainloop()