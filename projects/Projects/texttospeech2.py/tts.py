import tkinter as tk
from tkinter import filedialog, messagebox
import pyttsx3
import pytesseract
from PIL import Image
from PyPDF2 import PdfReader

# Initialize TTS engine
engine = pyttsx3.init()

def text_to_speech(text):
    """Converts given text to speech."""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        messagebox.showerror("Error", f"Text-to-Speech Error: {e}")

def open_text_file():
    """Reads text from a .txt file and converts it to speech."""
    filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if filepath:
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                text = file.read()
                text_to_speech(text)
        except Exception as e:
            messagebox.showerror("Error", f"File Read Error: {e}")

def open_pdf_file():
    """Reads text from a .pdf file and converts it to speech."""
    filepath = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    if filepath:
        try:
            reader = PdfReader(filepath)
            text = "\n".join(page.extract_text() for page in reader.pages)
            text_to_speech(text)
        except Exception as e:
            messagebox.showerror("Error", f"PDF Read Error: {e}")

def open_image_file():
    """Extracts text from an image using OCR and converts it to speech."""
    filepath = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff")])
    if filepath:
        try:
            image = Image.open(filepath)
            text = pytesseract.image_to_string(image)
            if text.strip():
                text_to_speech(text)
            else:
                messagebox.showinfo("Info", "No text detected in the image.")
        except Exception as e:
            messagebox.showerror("Error", f"Image Read Error: {e}")

def user_input_to_speech():
    """Gets user input from the text box and converts it to speech."""
    text = text_box.get("1.0", tk.END).strip()
    if text:
        text_to_speech(text)
    else:
        messagebox.showinfo("Info", "Please enter some text.")

# Initialize GUI
root = tk.Tk()
root.title("Text-to-Speech Converter")
root.geometry("500x400")

# Widgets
label = tk.Label(root, text="Text-to-Speech Converter", font=("Arial", 16))
label.pack(pady=10)

text_box = tk.Text(root, wrap=tk.WORD, height=10, width=50)
text_box.pack(pady=10)

user_input_button = tk.Button(root, text="Convert User Input to Speech", command=user_input_to_speech)
user_input_button.pack(pady=5)

text_file_button = tk.Button(root, text="Convert Text File to Speech", command=open_text_file)
text_file_button.pack(pady=5)

pdf_file_button = tk.Button(root, text="Convert PDF File to Speech", command=open_pdf_file)
pdf_file_button.pack(pady=5)

image_file_button = tk.Button(root, text="Convert Image to Speech", command=open_image_file)
image_file_button.pack(pady=5)

exit_button = tk.Button(root, text="Exit", command=root.quit)
exit_button.pack(pady=20)

# Run the GUI
root.mainloop()
