import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

img = None
result = None

# Upload image
def upload_image():
    global img
    path = filedialog.askopenfilename()
    img = cv2.imread(path)
    show_image(img)

# Show image in GUI
def show_image(image):
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = cv2.resize(image,(350,350))

    img_pil = Image.fromarray(image)
    img_tk = ImageTk.PhotoImage(img_pil)

    panel.config(image=img_tk)
    panel.image = img_tk

# Cartoon effect
def cartoon_effect():
    global result

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray,7)

    edges = cv2.adaptiveThreshold(
        blur,255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9,9
    )

    color = cv2.bilateralFilter(img,9,250,250)
    result = cv2.bitwise_and(color,color,mask=edges)

    show_image(result)

# Sketch effect
def sketch_effect():
    global result

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inv = 255-gray
    blur = cv2.GaussianBlur(inv,(21,21),0)
    invblur = 255-blur

    result = cv2.divide(gray,invblur,scale=256)
    result = cv2.cvtColor(result,cv2.COLOR_GRAY2BGR)

    show_image(result)

# Save image
def save_image():
    if result is not None:
        path = filedialog.asksaveasfilename(defaultextension=".jpg")
        cv2.imwrite(path,result)

# GUI
root = Tk()
root.title("Creative Cartoonizer App")
root.geometry("520x620")
root.configure(bg="#1e1e2f")  # Dark background

title = Label(root,
              text="🎨 Image Cartoonizer & Sketcher",
              font=("Helvetica",18,"bold"),
              bg="#1e1e2f",
              fg="white")
title.pack(pady=15)

panel = Label(root,bg="#1e1e2f")
panel.pack()

# Button style
btn_style = {
    "font":("Arial",12,"bold"),
    "width":20,
    "bd":0,
    "pady":8
}

btn1 = Button(root,text="📂 Upload Image",
              command=upload_image,
              bg="#4CAF50",fg="white",**btn_style)
btn1.pack(pady=8)

btn2 = Button(root,text="🎨 Cartoon Effect",
              command=cartoon_effect,
              bg="#2196F3",fg="white",**btn_style)
btn2.pack(pady=8)

btn3 = Button(root,text="✏ Sketch Effect",
              command=sketch_effect,
              bg="#FF9800",fg="white",**btn_style)
btn3.pack(pady=8)

btn4 = Button(root,text="💾 Save Image",
              command=save_image,
              bg="#9C27B0",fg="white",**btn_style)
btn4.pack(pady=8)

root.mainloop()