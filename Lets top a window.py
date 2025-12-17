from tkinter import *

root = Tk()
root.geometry("400x400")
root.title("Main window")

def topwindow():
    top = Toplevel()
    top.geometry("200x100")
    top.title("Topwindow")
    l2 = Label(top, text = "This is topwindow")
    l2.pack()

    top.mainloop()

l1 = Label(root, text = "This is rootwindow")
l1.pack()
b1 = Button(root, text = "rootwindow", command=topwindow)
b1.pack()

root.mainloop()