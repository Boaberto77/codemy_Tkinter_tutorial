from tkinter import *
from PIL import ImageTk, Image

root = Tk()
root.title("Hello World!")
root.geometry("400x400")
root.iconbitmap('c:/guis/codemy.ico')

# Create clicked function

def clicked():
	global my_label2
	my_label2 = Label(root, text="Hello " + e.get())
	my_label2.pack()

# Hide Function
def hide():
	my_label2.pack_forget()
	# my_label2.destroy()

# Show Function
def show():
	my_label2.pack()

# Create labels
my_label = Label(root, text="Enter Your name:")
my_label.pack()

# Create Entry Widget Input Box
e = Entry(root, font=("Helvtica", 18))
e.pack(pady=20)

# Create Buttons
my_button = Button(root, text="Click Me!", command=clicked)
my_button.pack(pady=20)

hide_button = Button(root, text="Hide", command=hide)
hide_button.pack(pady=20)

show_button = Button(root, text="Show", command=show)
show_button.pack(pady=20)














root.mainloop()


