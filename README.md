# 🖼️ Image Watermarking GUI

A simple and beginner-friendly Python GUI application built with **Tkinter** and **Pillow** that allows you to add watermark text to images with just a few clicks.

---

## 📸 Features

- Select `.jpg`, `.png`, `.jpeg`, or `.gif` image files
- Enter custom watermark text
- Watermark is added to the top-left corner of the image
- Automatically saves the new image with a `_watermarked` suffix
- Easy-to-use graphical interface (no command line needed)

---

## 🧰 Requirements

Make sure you have the following installed:

- Python 3.6 or newer
- Pillow (Python Imaging Library)
- Tkinter (comes pre-installed with Python on most systems)

### Install dependencies

```bash
pip install pillow
```

---

## 🚀 How to Run

1. Clone the repository or download the source code.

```bash
git clone https://github.com/yourusername/image-watermarking-gui.git
cd image-watermarking-gui
```

2. Run the application

```bash
python main.py
```

3. Use the GUI:
   - Step 1: Select an image file
   - Step 2: Enter watermark text
   - Step 3: Click "Generate Watermark"

The watermarked image will be saved in the **same folder** as the original image, with `_watermarked` added to the filename.

---

## 📝 Notes

- The app attempts to load the Arial font from `C:/Windows/Fonts/arial.ttf`.
  - On non-Windows systems, it will fall back to a default font.
- The watermark is added in the top-left corner with color `(135, 206, 235)`.

---

## 📁 Project Structure

```
image-watermarking-gui/
├── main.py                           # Main application script
├── README.md                         # Project documentation
├── sample_img.png                    # Sample Image
├── sample_img_watermarked.jpg        # Sample Watermarked Image

```

---

## 🧑‍💻 Author

**Muhammad Hammad Ashraf**  
GitHub: (https://github.com/CoreXManziod)

---

## 📄 License

This project is licensed under the [MIT License](https://choosealicense.com/licenses/mit/).

---

## 💡 Future Improvements

- [ ] Let user choose watermark position
- [ ] Add font size, font color, and font style selection
- [ ] Drag and drop support
- [ ] Add watermark image support
- [ ] Preview before saving
