from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("AT/GC Ratio & Moleculer Weight Tool")
root.geometry("500x500")

Label(root, text="Sequence Title" ).pack()
seq_entry = Entry(root, width=40)
seq_entry.pack()

Label(root, text="Enter DNA Sequence").pack()
dna_text = Text(root, width=40, height=5)
dna_text.pack()

molecular_type = StringVar()
molecular_type.set("ssDNA")
Radiobutton(root, text="Single-Stranded", variable=molecular_type, value="ssDNA").pack()
Radiobutton(root, text="Double-Stranded", variable=molecular_type, value="dsDNA").pack()

def calculate():
    seq_entry.get().strip()
    dna_sequence = dna_text.get("1.0", END).strip().upper()

    if dna_sequence == "":
        messagebox.showerror("Error", "DNA sequence cannot be empty")
        return

    for base in dna_sequence:
        if base not in "ATGC":
            messagebox.showerror("Error", "Invalid DNA sequence")
            return

    a_count = dna_sequence.count("A")
    t_count = dna_sequence.count("T")
    g_count = dna_sequence.count("G")
    c_count = dna_sequence.count("C")
    at_count = a_count + t_count
    gc_count = g_count + c_count

    if gc_count == 0:
        ratio_count = "Undefined (GC count is 0)"
    else:
        ratio_count = str(round(gc_count / at_count, 2))

    dna_sequence_len = len(dna_sequence)
    if molecular_type.get() == "ssDNA":
        mol_weight = dna_sequence_len * 330
    else:
        mol_weight = dna_sequence_len * 660

    result = (
        "Sequence Title: " + str(seq_entry.get()) +
        "\nSequence Length: " + str(dna_sequence_len) +
        "\nAT Count: " + str(a_count) +
        "\nGC Count: " + str(g_count) +
        "\nAT/GC Ratio: " + str(ratio_count) +
        "\nDNA Type: " + str(molecular_type.get()) +
        "\nEstimated Molecular Weight: " + str(mol_weight)
    )

    messagebox.showinfo("Calculation & Estimation", result)

def clear():
    seq_entry.delete(0, END)
    dna_text.delete("1.0", END)

Button(root, text="Calculate", command=calculate, width= 20).pack()
Button(root, text="Clear", command=clear, width= 20).pack()

root.mainloop()