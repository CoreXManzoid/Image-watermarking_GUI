from tkinter import messagebox, filedialog
import tkinter as tk
from PIL import Image, ImageDraw, ImageFont

# Adjusting Window
window = tk.Tk()
window.title('Image Watermarking GUI')
window.config(padx=50, pady=50, bg='pink')
window.minsize(850,350)
file = False # selected file initilize to zero.
def generate_watermark():
    """Generate watermarked image with given text and image and save in the same folder with watermark.jpg name."""
    global file
    if not file:
        messagebox.showerror(title="Oops. Something wrong there.", message="Please Select an image")
    else:
        image = Image.open(file)
        img = ImageDraw.Draw(image)
        
        # watermark Specifications
        try:
            font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 20)
        except:
            font = ImageFont.load_default(20)
        position = (10,8)
        color = (135, 206, 235)
        text = Entry.get()
        img.text(xy=position, text=text, fill=color, font=font)
        
        # Generating New generated image path.
        path = "/".join(file.split('/')[:-1])
        name = file.split('/')[-1].split('.')[0]
        new_name = f"/{name}_watermarked.jpg"
        path = path + new_name
        
        image = image.convert("RGB")
        image.save(path)
        messagebox.showinfo(title='Success', message=f"Your picture is saved in following Path : \n {path}")
        Entry.delete(0, tk.END)      
def select_image():
    """Alow user to select file from file explorer."""
    global file
    file = filedialog.askopenfilename(title="Select an Image",filetypes=[("Image Files",'*.jpg;*.png;*.jpeg;*gif' )])


#--------------------------- GUI Interface -----------------------------------#
button_1 = tk.Button(text='1. Select image', command=select_image , font=('Arial', 12, 'normal'))
button_1.grid(padx=25, pady=25, row=0, column=2)

label_1 = tk.Label(text='2. WaterMark Text', font=('Arial', 12, 'normal'), bg='pink')
label_1.grid(padx=25, row=1, column=2)  

Entry = tk.Entry(font=('Arial', 12, 'normal'))
Entry.focus()
Entry.config(width=20)
Entry.grid(padx=25, row=3, column=2)  

button_2 = tk.Button(text="3. Generate Watermark", command=generate_watermark, font=('Arial', 12, 'normal'))
button_2.grid(padx=25, pady=25,row=4, column=2)


title_label = tk.Label(text="IMG Watermark", font=('Courier', 50, "bold"), bg='pink',  fg="#58a76b")
title_label.grid(column=0, row=1, rowspan=3)


window.mainloop()