from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("DNA to RNA Transcription Tool")
root.geometry("400x400")

Label(root, text="Enter DNA Sequence").pack()
seq_input = Entry(root, width=40)
seq_input.pack()

def convert():
    dna_sequence = seq_input.get().strip().upper()

    if dna_sequence == "":
        messagebox.showerror("Error", "DNA Sequence cannot be empty")
        return

    valid_bases = "ATGC"
    for base in dna_sequence:
        if base not in valid_bases:
            messagebox.showerror("Error", "Invalid DNA Sequence")
            return

    rna_sequence = dna_sequence.replace("T", "U")

    result = (
        "DNA Sequence: " + str(dna_sequence) +
        "\nRNA Sequence: " + str(rna_sequence)
    )

    messagebox.showinfo("Transcription Result", result)




Button(root, text="Convert DNA -> RNA", command=convert, width=20).pack()

root.mainloop()