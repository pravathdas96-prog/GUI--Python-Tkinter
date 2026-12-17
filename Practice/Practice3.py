from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("DNA Reverse Complement & Tm Calculator")
root.geometry("500x500")

Label(root, text="Primer ID").pack()
primer_entry = Entry(root, width=20)
primer_entry.pack()

Label(root, text="DNA Sequence").pack()
dna_seq = Text(root, width=20, height=5)
dna_seq.pack()

output_mode = StringVar()
output_mode.set("A")
Radiobutton(root, text="Standard Complement", variable=output_mode, value="STANDARD").pack()
Radiobutton(root, text="Reverse Complement", variable=output_mode, value="REVERSE").pack()

def process_primer():
    primer_entry.get().strip()
    dna_sequence = dna_seq.get(1.0, END).strip().upper()

    if dna_sequence == "":
        messagebox.showerror("Error", "DNA Sequence cannot be empty")
        return

    for base in dna_sequence:
        if base not in "ATCG":
            messagebox.showerror("Error", "DNA Sequence can only be A,T,C,G.")
            return

    a_count = dna_sequence.count("A")
    t_count = dna_sequence.count("T")
    g_count = dna_sequence.count("G")
    c_count = dna_sequence.count("C")

    if len(dna_sequence) < 14:
        tm = (a_count + t_count) * 2 + (g_count + c_count) * 4
    else:
        tm = 64.9 + 41 * ((g_count + c_count) - 16.4) / len(dna_sequence)

    comp_map = str.maketrans("ATGC", "TACG")
    comp_seq = dna_sequence.translate(comp_map)

    if output_mode.get() == "STANDARD":
        output_seq = comp_seq
        mode = "Standard Complement"
    else:
        output_seq = comp_seq[::-1]
        mode = "Reverse Complement"

    result = (
        "Primer ID: " + primer_entry.get() +
        "\nOriginal Sequence: " + str(dna_sequence) +
        "\nSequence Length: " + str(len(dna_sequence)) +
        "\nSelected Output Mode: " + str(mode) +
        "\nConverted Sequence: " + str(output_seq) +
        "\nEstimated Melting Temperature: " + str(tm) + "(°C)"
    )

    messagebox.showinfo("Complement & Tm Calculation", result)

def clear():
    primer_entry.delete(0, END)
    dna_seq.delete("1.0", END)

Button(root, text="Process Primer", command=process_primer, width= 20).pack()
Button(root, text="Clear", command=clear, width= 20).pack()

root.mainloop()