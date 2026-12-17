from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Crop Genetic Sequence Tools")
root.geometry("450x550")

Label(root, text="DNA Sequence:").pack()
seq_text = Text(root, height=4, width=40)
seq_text.pack()

Label(root, text="Search Pattern:").pack()
pattern_entry = Entry(root, width=40)
pattern_entry.pack()

Label(root, text="Selected Options:").pack()
Checkbutton(root, text="Count substring").pack()
Checkbutton(root, text="Check starting character").pack()
Checkbutton(root, text="Check pattern matching").pack()

def analyze_genetic_sequence():
    sequence = seq_text.get("1.0", END).strip().upper()
    pattern = pattern_entry.get().strip().upper()

    if not sequence:
        messagebox.showerror("Error", "Sequence cannot be empty.")
        return
    if not pattern:
        messagebox.showerror("Error", "Search pattern cannot be empty.")
        return

    seq_length = len(sequence)
    first_char = sequence[0] if sequence else ""

    orig_count = sequence.count(pattern)

    modified_seq = sequence.replace('T', 'U')

    mod_count = modified_seq.count(pattern)

    report = (
        f"Sequence Length : {seq_length}\n"
        f"First Character : {first_char}\n"
        f"Pattern : {pattern}\n"
        f"Original Pattern Count : {orig_count}\n"
        f"Modified Sequence:\n{modified_seq}\n"
        f"Modified Pattern Count : {mod_count}\n"
    )

    report_text.config(state=NORMAL)
    report_text.delete("1.0", END)
    report_text.insert(END, report)
    report_text.config(state=DISABLED)

Button(root, text="Analyze Sequence", command=analyze_genetic_sequence).pack()

frame = Frame(root)
frame.pack()
scrollbar = Scrollbar(frame)
scrollbar.pack(side=RIGHT, fill=Y)
report_text = Text(frame, height=8, width=45, yscrollcommand=scrollbar.set, state=DISABLED)
report_text.pack(side=LEFT)
scrollbar.config(command=report_text.yview)

root.mainloop()