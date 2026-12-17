from tkinter import *
from tkinter import ttk, messagebox

root = Tk()
root.title("DNA Sequence Processor")
root.geometry("450x600")

Label(root, text="DNA Sequence:").pack()
seq_text = Text(root, height=4, width=40)
seq_text.pack()

Label(root, text="Sequence ID:").pack()
id_entry = Entry(root, width=40)
id_entry.pack()

Label(root, text="Select Operation:").pack(pady=5)
combo = ttk.Combobox(root, values=["Reverse Sequence", "Complement Sequence", "Reverse Complement"], state="readonly")
combo.set("Reverse Sequence")
combo.pack()

def analyze_sequence():
    sequence = seq_text.get("1.0", END).strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "Sequence cannot be empty.")
        return

    valid_bases = "ATGC"
    for base in sequence:
        if base not in valid_bases:
            messagebox.showerror("Error", "Invalid. Only A, T, G and C are allowed.")
            return

    first_char = sequence[0] if sequence else ""
    seq_length = len(sequence)

    reversed_seq = sequence[::-1]

    comp_map = str.maketrans('ATGC', 'TACG')
    complement_seq = sequence.translate(comp_map)

    rev_comp_seq = complement_seq[::-1]

    report = (
        f"Original Sequence : {sequence}\n"
        f"First Character : {first_char}\n"
        f"Sequence Length : {seq_length}\n"
        f"Reversed Sequence : {reversed_seq}\n"
        f"Complementary Sequence : {complement_seq}\n"
        f"Reverse Complement : {rev_comp_seq}\n"
    )

    report_text.config(state=NORMAL)
    report_text.delete("1.0", END)
    report_text.insert(END, report)
    report_text.config(state=DISABLED)

seq_frame = Frame(root)
seq_frame.pack()
seq_scroll = Scrollbar(seq_frame)
seq_scroll.pack(side=RIGHT, fill=Y)
report_text = Text(seq_frame, height=5, width=40, yscrollcommand=seq_scroll.set, state=DISABLED)
report_text.pack(side=LEFT)
seq_scroll.config(command=report_text.yview)

Button(root, text="Analyze Sequence", command=analyze_sequence).pack()

root.mainloop()