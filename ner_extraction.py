import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import spacy
import os

try:
    nlp = spacy.load("en_core_web_sm")
except:
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def extract_entities():
    text = text_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Input Error", "Please enter or load some text first!")
        return

    doc = nlp(text)
    output_box.delete("1.0", tk.END)
    if doc.ents:
        for ent in doc.ents:
            output_box.insert(tk.END, f"{ent.text} → {ent.label_}\n")
    else:
        output_box.insert(tk.END, "No named entities found.")

def load_file():
    file_path = filedialog.askopenfilename(
        title="Select News Article",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, content)
def clear_text():
    text_box.delete("1.0", tk.END)
    output_box.delete("1.0", tk.END)

root = tk.Tk()
root.title("Named Entity Extractor for News Articles")
root.geometry("700x600")
root.config(bg="#f3f3f3")
tk.Label(root, text="Named Entity Extractor", font=("Arial", 18, "bold"), bg="#f3f3f3", fg="#2b2b2b").pack(pady=10)
tk.Label(root, text="Enter or Load News Text:", font=("Arial", 12), bg="#f3f3f3").pack()
text_box = scrolledtext.ScrolledText(root, width=80, height=10, wrap=tk.WORD)
text_box.pack(pady=5)
button_frame = tk.Frame(root, bg="#f3f3f3")
button_frame.pack(pady=5)
tk.Button(button_frame, text="Load File", command=load_file, bg="#4caf50", fg="white", width=12).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Extract Entities", command=extract_entities, bg="#2196f3", fg="white", width=15).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Clear", command=clear_text, bg="#f44336", fg="white", width=10).grid(row=0, column=2, padx=5)
tk.Label(root, text="Extracted Entities:", font=("Arial", 12), bg="#f3f3f3").pack()
output_box = scrolledtext.ScrolledText(root, width=80, height=12, wrap=tk.WORD, fg="blue")
output_box.pack(pady=5)

root.mainloop()
