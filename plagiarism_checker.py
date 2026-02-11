import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import re

# ===============================
# FILE READER
# ===============================

def read_txt(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def read_docx(path):
    from docx import Document
    doc = Document(path)
    return " ".join(p.text for p in doc.paragraphs)

def read_pdf(path):
    import PyPDF2
    text = ""
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def load_file(path):
    if path.endswith(".txt"):
        return read_txt(path)
    elif path.endswith(".docx"):
        return read_docx(path)
    elif path.endswith(".pdf"):
        return read_pdf(path)
    else:
        raise ValueError("Format file tidak didukung")

# ===============================
# TEXT NORMALIZATION
# ===============================

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    return text.split()

# ===============================
# RABIN–KARP WORD MATCHING
# ===============================

def rabin_karp_words(words1, words2):
    set2 = set(words2)
    matches = set()

    for w in words1:
        if w in set2 and len(w) > 3:
            matches.add(w)

    return matches

# ===============================
# GUI LOGIC
# ===============================

def browse_file(entry):
    path = filedialog.askopenfilename(
        filetypes=[
            ("Documents", "*.txt *.pdf *.docx")
        ]
    )
    entry.delete(0, tk.END)
    entry.insert(0, path)

def check_plagiarism():
    try:
        text1 = load_file(file1_entry.get())
        text2 = load_file(file2_entry.get())

        words1 = normalize(text1)
        words2 = normalize(text2)

        matches = rabin_karp_words(words1, words2)

        similarity = (len(matches) / max(len(set(words1)), 1)) * 100

        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, f"Jumlah kata sama : {len(matches)}\n")
        result_box.insert(tk.END, f"Tingkat kemiripan: {similarity:.2f}%\n\n")
        result_box.insert(tk.END, "Kata yang sama:\n")
        result_box.insert(tk.END, ", ".join(sorted(matches)))

        status.set("✔ Analisis selesai")

    except Exception as e:
        messagebox.showerror("Error", str(e))
        status.set("✖ Terjadi kesalahan")

# ===============================
# GUI LAYOUT
# ===============================

root = tk.Tk()
root.title("Plagiarism Checker - Rabin Karp")
root.geometry("800x600")
root.resizable(True, True)
root.state('zoomed') # Make the window start maximized

ttk.Label(root, text="Plagiarism Checker", font=("Segoe UI", 18, "bold")).pack(pady=10)

frame = ttk.Frame(root)
frame.pack(pady=10)

ttk.Label(frame, text="Dokumen 1").grid(row=0, column=0, sticky="w")
file1_entry = ttk.Entry(frame, width=60)
file1_entry.grid(row=0, column=1, padx=5)
ttk.Button(frame, text="Browse", command=lambda: browse_file(file1_entry)).grid(row=0, column=2)

ttk.Label(frame, text="Dokumen 2").grid(row=1, column=0, sticky="w")
file2_entry = ttk.Entry(frame, width=60)
file2_entry.grid(row=1, column=1, padx=5)
ttk.Button(frame, text="Browse", command=lambda: browse_file(file2_entry)).grid(row=1, column=2)

ttk.Button(root, text="CEK PLAGIARISME", command=check_plagiarism).pack(pady=15)

result_box = tk.Text(root, height=12, wrap="word")
result_box.pack(padx=20, pady=5, fill="both")

status = tk.StringVar()
status.set("Siap")
ttk.Label(root, textvariable=status, font=("Segoe UI", 10, "bold")).pack(pady=5)

root.mainloop()
