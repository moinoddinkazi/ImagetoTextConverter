import requests
from PIL import Image
import pytesseract
import io
import tkinter as tk
from tkinter import filedialog
import os

# If you're on Windows, set the Tesseract path manually (uncomment below and edit if needed)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def image_url_to_text(image_url):
    try:
        # Download image from URL
        response = requests.get(image_url)
        response.raise_for_status()
        img = Image.open(io.BytesIO(response.content))

        # Extract text
        text = pytesseract.image_to_string(img)

        # Ask user to select folder
        root = tk.Tk()
        root.withdraw()  # Hide the main Tkinter window
        folder_selected = filedialog.askdirectory(title="Select Folder to Save TXT File")

        if not folder_selected:
            print("❌ No folder selected. Exiting...")
            return

        # Save file as output.txt
        file_path = os.path.join(folder_selected, "output.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"✔ File saved at: {file_path}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    url = input("Enter Image URL: ")
    image_url_to_text(url)
