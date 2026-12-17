from tkinter import *
from tkinter import ttk, messagebox

root = Tk()
root.title("DNA Base Pair Analyzer")
root.geometry("450x550")

Label(root, text="DNA Sequence:").pack()
seq_text = Text(root, height=4, width=40)
seq_text.pack()

Label(root, text="Select Operation:").pack()
combo = ttk.Combobox(root, values=["Count A-T Pairs", "Count T-A Pairs", "Count G-C Pairs", "Count C-G Pairs"],state="select")
combo.set("Count A-T Pairs")
combo.pack()

def analyze_pairs():
    sequence = seq_text.get("1.0", END).strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "DNA Sequence cannot be empty")
        return

    valid_bases = "ATGC"
    for base in sequence:
        if base not in valid_bases:
            messagebox.showerror("Error", "Invalid. Only A,T,G,C are allowed")
            return

    pairs = [sequence[i:i + 2] for i in range(0, len(sequence) - 1, 2)]

    at_count = pairs.count("AT")
    ta_count = pairs.count("TA")
    gc_count = pairs.count("GC")
    cg_count = pairs.count("CG")

    total_pairs = len(pairs)

    report = (
        f"Sequence Length : {len(sequence)}\n"
        f"A-T Pairs : {at_count}\n"
        f"T-A Pairs : {ta_count}\n"
        f"G-C Pairs : {gc_count}\n"
        f"C-G Pairs : {cg_count}\n"
        f"Total Pairs : {total_pairs}\n"
    )

    report_text.config(state=NORMAL)
    report_text.delete("1.0", END)
    report_text.insert(END, report)
    report_text.config(state=DISABLED)

Button(root, text="Analyze Base Pairs", command=analyze_pairs).pack()

frame = Frame(root)
frame.pack()
scrollbar = Scrollbar(frame)
scrollbar.pack(side=RIGHT, fill=Y)
report_text = Text(frame, height=5, width=40, yscrollcommand=scrollbar.set, state=DISABLED)
report_text.pack(side=LEFT)
scrollbar.config(command=report_text.yview)

root.mainloop()