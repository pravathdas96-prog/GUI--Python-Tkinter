from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("GC Content Calculator")
root.geometry("400x400")

Label(root, text="Enter DNA Sequence").pack()
dna_seq = Text(root, height=4, width=20)
dna_seq.pack()

def calculate():
    sequence = dna_seq.get(1.0, END).strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "DNA Sequence Required")
        return

    valid_bases = "ATGC"
    for base in sequence:
        if base not in valid_bases:
            messagebox.showerror("Error", "Invalid DNA Sequence")
            return

    num_g = sequence.count("G")
    num_c = sequence.count("C")
    percent_gc = (num_g + num_c) / len(sequence) * 100

    result = (
        "Total length: " + str(len(sequence)) +
        "\nNumber of G: " + str(num_g) +
        "\nNumber of C: " + str(num_c) +
        "\nGC percentage: " + str(percent_gc) + "%"
    )

    messagebox.showinfo("GC Calculation", result)

Button(root, text="Calculate GC %", command=calculate, width=20).pack()

root.mainloop()