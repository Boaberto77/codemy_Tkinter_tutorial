from tkinter import *
from tkinter import colorchooser

root = Tk()
root.title("Hello World!")
root.geometry("400x400")
root.iconbitmap('c:/guis/codemy.ico')

def colour():
	my_color = colorchooser.askcolor()[1]
	my_label = Label(root, text=my_color).pack()
	my_label2 = Label(root, text="You Picked a Colour!!", font=("Helvetica",32), bg=my_color).pack()

my_button = Button(root, text="Pick a Colour", command=colour).pack()

root.mainloop()