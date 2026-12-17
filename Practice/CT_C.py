from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("DNA <-> RNA Sequence Conversion Tool")
root.geometry("500x500")

seq_label = Label(root, text="Sequence Input")
seq_label.pack()
seq_entry = Entry(root, width=40)
seq_entry.pack()

convert_type = StringVar()
Radiobutton(root, text="Convert DNA -> RNA", variable=convert_type, value="DNA -> RNA").pack()
Radiobutton(root, text="Convert RNA -> DNA", variable=convert_type, value="RNA -> DNA").pack()

def convert():
    global convert_seq, count_change
    sequence = seq_entry.get().strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "Sequence cannot be empty")
        return

    if convert_type.get() == "DNA -> RNA":
        for base in sequence:
            if base not in "ATGC":
                messagebox.showerror("Error", "Invalid DNA Sequence")
                return
        convert_seq = sequence.replace("T", "U")
        count_change = convert_seq.count("U")

    if convert_type.get() == "RNA -> DNA":
        for base in sequence:
            if base not in "AUGC":
                messagebox.showerror("Error", "Invalid RNA Sequence")
                return
        convert_seq = sequence.replace("U", "T")
        count_change = convert_seq.count("T")

    result = (
        "Original Sequence: " + str(sequence) +
        "\nConverted Sequence: " + str(convert_seq) +
        "\nSequence Type: " + str(convert_type.get()) +
        "\nCount Number of Changes: " + str(count_change)
    )

    messagebox.showinfo("Sequence Conversion", result)


Button(root, text="Convert", command=convert, width=20).pack()

root.mainloop()