from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Biological Sequence Analyzer")
root.geometry("500x500")

gene_name = Label(root, text="Gene Name")
gene_name.pack()
gene_entry = Entry(root, width=40)
gene_entry.pack()

dna_sequence = Label(root, text="DNA Sequence")
dna_sequence.pack()

seq_text = Text(root, height=5, width=40)
seq_text.pack()

seq_type = StringVar()
Radiobutton(root, text="DNA Sequence", variable=seq_type, value="DNA").pack()
Radiobutton(root, text="RNA Sequence", variable=seq_type, value="RNA").pack()

def analyze():
    sequence = seq_text.get("1.0", END).strip()

    if sequence == "":
        messagebox.showerror("Error", "Sequence cannot be empty")
    else:
        result = (
            "Gene Name: " + gene_entry.get() +
            "\nSelected sequence type: " + seq_type.get() +
            "\nSequence length: " + str(len(sequence))
        )

        messagebox.showinfo("Result", result)

Button(root, text="Analyze", command=analyze, width=40).pack()

root.mainloop()