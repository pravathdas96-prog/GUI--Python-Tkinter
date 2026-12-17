from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("DNA Sequence Analyzer Tool")
root.geometry("400x400")

Label(root, text="Sequence ID").pack()
id_entry = Entry(root, width=40)
id_entry.pack()

Label(root, text="DNA Sequence").pack()
seq_input = Text(root, height=5, width=40)
seq_input.pack()

def analyze():
    sequence = seq_input.get("1.0", END).strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "DNA sequence cannot be empty")
        return

    valid_bases = "ATGC"
    for base in sequence:
        if base not in valid_bases:
            messagebox.showerror("Error",
                                 "Invalid DNA sequence. Use only A,T,G,C.")
            return

    a_count = sequence.count("A")
    t_count = sequence.count("T")
    g_count = sequence.count("G")
    c_count = sequence.count("C")

    result = (
        "Sequence ID: " + id_entry.get() +
        "\nSequence length: " + str(len(sequence)) +
        "\nAdenine(A): " + str(a_count) +
        "\nThymine(T): " + str(t_count) +
        "\nGuanine(G): " + str(g_count) +
        "\nCytosine(C): " + str(c_count)
    )

    messagebox.showinfo("DNA Analysis Result", result)

def clear():
    id_entry.delete(0, END)
    seq_input.delete("1.0", END)

analyze_button = Button(root, text="Analyze Sequence", command=analyze, width=20)
analyze_button.pack()
clear_button = Button(root, text="Clear", command=clear, width=20)
clear_button.pack()

root.mainloop()