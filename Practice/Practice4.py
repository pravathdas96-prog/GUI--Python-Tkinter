from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("DNA Palindrome & Hairpin Detector Tool")
root.geometry("500x500")

Label(root, text="Locus ID").pack()
locus_entry = Entry(root, width=20)
locus_entry.pack()

Label(root, text="DNA Sequence").pack()
dna_seq = Text(root, width=20, height=5)
dna_seq.pack()

detection_type = StringVar()
Radiobutton(root, text="Standard Palindrome", variable=detection_type, value="Exact Mirror").pack()
Radiobutton(root, text="Inverted Repeat", variable=detection_type, value="Hairpin Stem").pack()

def check_seq():
    locus_entry.get().strip()
    sequence = dna_seq.get(1.0, END).strip().upper()

    if sequence == "":
        messagebox.showerror("Error", "Please enter a DNA sequence.")
        return

    for base in sequence:
        if base not in "ATCG":
            messagebox.showerror("Error", "Please enter a DNA sequence.")
            return

    if detection_type.get() == "Exact Mirror":
        detection = "Standard Palindrome"
        com_seq = sequence[::-1]
        if com_seq == sequence:
            status = "Is Standard Palindrome"
        else:
            status = "Not a Palindrome"

    else:
        detection = "Inverted Repeat"
        com_map = str.maketrans("ATGC", "TACG")
        com_seq = sequence.translate(com_map)
        if com_seq == sequence:
            status = "Forms Hairpin Stem"
        else:
            status = "No Hairpin Potential"

    result =(
        "Locus ID: " + locus_entry.get() +
        "\nOriginal Sequence: " + str(sequence) +
        "\nSequence Length: " + str(len(sequence)) +
        "\nDetection Type: " + str(detection) +
        "\nMatched Comparison Sequence: " + str(com_seq) +
        "\nStructure Status: " + status
    )

    messagebox.showinfo("Palindrome & Hairpin Detection", result)

def clear():
    locus_entry.delete(0, END)
    dna_seq.delete("1.0", END)

Button(root, text="Check Sequence", command=check_seq, width= 20).pack()
Button(root, text= "Clear", command=clear, width= 20).pack()

root.mainloop()