from tkinter import *
from PIL import ImageTk, Image
from tkinter import filedialog

root = Tk()
root.title("Hello World!")
root.geometry("500x500")
root.iconbitmap('c:/guis/codemy.ico')

# Create open dialog box function
def open_image():
	# Open File Dialog Box
	root.filename = filedialog.askopenfilename(initialdir='/guis', title="Open An Image File", filetypes=(("PNG Files", "*.png" ), ("JPG Files", "*.jpg"), ("All Files", "*.*")))
	# my_label = Label(root, text=root.filename).pack(pady=10)
	global my_image
	# Open image and place on screen
	my_image = ImageTk.PhotoImage(Image.open(root.filename))
	img_label = Label(root, image=my_image)
	img_label.pack(pady=10)


my_button = Button(root, text="Open Image", command=open_image).pack(pady=10)

root.mainloop()