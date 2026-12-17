from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("DNA Codon Counter & Translation Tool")
root.geometry("500x500")

Label(root, text="Sample ID").pack()
sample_entry = Entry(root, width=20)
sample_entry.pack()

Label(root, text="DNA Sequence").pack()
dna_text = Text(root, width=20, height=5)
dna_text.pack()

target_codon = StringVar()
target_codon.set("ATG")
Radiobutton(root, text="Start Codon", variable=target_codon, value="ATG").pack()
Radiobutton(root, text="Stop Codon", variable=target_codon, value="TAA/TAG/TGA").pack()

def analyze():
    sample_entry.get().strip()
    dna_sequence = dna_text.get("1.0", END).strip().upper()

    if dna_sequence == "":
        messagebox.showerror("Error", "DNA sequence cannot be empty")
        return

    for base in dna_sequence:
        if base not in "ATGC":
            messagebox.showerror("Error", "Invalid DNA sequence. Use only A, T, G, C.")
            return

    if target_codon.get() == "ATG":
        codon_type = "Start Codon"
        count_codon = dna_sequence.count("ATG")
    else:
        codon_type = "Stop Codon"
        count_codon = dna_sequence.count("TAA") + dna_sequence.count("TAG") + dna_sequence.count("TGA")

    triplets = [dna_sequence[i:i+3] for i in range(0, len(dna_sequence), 3)]
    formatted_seq = "-".join(triplets)

    result = (
        "Sample ID: " + str(sample_entry.get()) +
        "\nSequence Length: " + str(len(dna_sequence)) +
        "\nSelected Codon Type: " + str(codon_type) +
        "\nCodon Count: " + str(count_codon) +
        "\nFormatted Codon Triplets: " + str(formatted_seq)
    )

    messagebox.showinfo("Codon Count & Translation", result)

def clear():
    sample_entry.delete(0, END)
    dna_text.delete("1.0", END)

Button(root, text="Analyze & Translate", command=analyze, width= 20).pack()
Button(root, text="Clear", command= clear, width=20).pack()

root.mainloop()