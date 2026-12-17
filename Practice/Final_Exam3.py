from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Machinery Code Similarity Analyzer")
root.geometry("400x500")

Label(root, text="Machine Code 1:").pack()
entry_code1 = Entry(root, width=40)
entry_code1.pack()

Label(root, text="Machine Code 2:").pack()
entry_code2 = Entry(root, width=40)
entry_code2.pack()

Checkbutton(root, text="Character Matching").pack()
Checkbutton(root, text="Substring Matching").pack()
Checkbutton(root, text="Length Comparison").pack()

def analyze_similarity():
    code1 = entry_code1.get().strip().upper()
    code2 = entry_code2.get().strip().upper()

    if not code1 or not code2:
        messagebox.showerror("Error", "Machine codes cannot be empty.")
        return

    len1 = len(code1)
    len2 = len(code2)
    same_length = "Yes" if len1 == len2 else "No"

    matching_chars = 0
    min_length = min(len1, len2)

    common_substring = ""

    for i in range(min_length):
        if code1[i] == code2[i]:
            matching_chars += 1
            common_substring += code1[i]

    max_len = max(len1, len2)
    similarity_pct = (matching_chars / max_len) * 100 if max_len > 0 else 0

    report = (
        f"Code 1 Length : {len1}\n"
        f"Code 2 Length : {len2}\n"
        f"Same Length : {same_length}\n"
        f"Matching Characters : {matching_chars}\n"
        f"Common Substring : {str(common_substring)}\n"
        f"Similarity Percentage : {similarity_pct:.2f}%\n"
    )

    report_text.config(state=NORMAL)
    report_text.delete("1.0", END)
    report_text.insert(END, report)
    report_text.config(state=DISABLED)

Button(root, text="Analyze Similarity", command=analyze_similarity).pack(pady=10)

frame = Frame(root)
frame.pack()
scrollbar = Scrollbar(frame)
scrollbar.pack(side=RIGHT, fill=Y)
report_text = Text(frame, height=8, width=40, yscrollcommand=scrollbar.set, state=DISABLED)
report_text.pack(side=LEFT)
scrollbar.config(command=report_text.yview)

root.mainloop()