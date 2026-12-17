from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("Detect Restriction Enzyme Recognition Sites")
root.geometry("500x500")

Label(root, text="Enter DNA Sequence").pack()
dna_entry = Entry(root, width=20)
dna_entry.pack()

enzyme = StringVar()
enzyme.set("EcoRI")
Radiobutton(root, text="EcoRI", variable=enzyme, value="GAATTC").pack()
Radiobutton(root, text="BamHI", variable=enzyme, value="GGATCC").pack()
Radiobutton(root, text="HindIII", variable=enzyme, value="AAGCTT").pack()

def search():
    global pattern
    sequence = dna_entry.get().strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "DNA Sequence cannot be empty")
        return

    valid_bases = "ATGC"
    for base in sequence:
        if base not in valid_bases:
            messagebox.showerror("Error", "Only A,T,G,C are allowed")
            return

    if enzyme.get() == "GAATTC":
        pattern = "GAATTC"
    elif enzyme.get() == "GGATCC":
        pattern = "GGATCC"
    elif enzyme.get() == "AAGCTT":
        pattern = "AAGCTT"

    position = []
    start = 0

    while True:
        pos = sequence.find(pattern, start)
        if pos == -1:
            break
        position.append(str(pos))
        start = pos + 1

    occurrences = len(position)

    if occurrences > 0:
        presence = "Found"
        pos_str = ", ".join(position)
    else:
        presence = "Not Found"
        pos_str = "None"

    result = (
        "Selected Enzyme: " + str(enzyme.get())  +
        "\nRecognition Sequence: " + str(pattern) +
        "\nOccurrences: " + str(occurrences) +
        "\nPresence: " + str(presence) +
        "\nPositions: " + str(pos_str)
    )

    messagebox.showinfo("Restriction Enzyme Recognition", result)

Button(root, text="Search", width=20, command=search).pack()

root.mainloop()