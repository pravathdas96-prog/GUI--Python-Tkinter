from tkinter import *
from tkinter import ttk, Menu
from tkinter import messagebox

root = Tk()
root.title("Agrisense Yield Predictor")
root.geometry("500x500")

menubar = Menu(root)
file_menu = Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)
root.config(menu=menubar)

mode_var = StringVar()
mode_var.set("Walk-forward Validation")
mode_mb = Menubutton(root, text="Select Validation Mode", relief=RAISED)
mode_mb.pack()
mode_mb.menu = Menu(mode_mb, tearoff=0)
mode_mb['menu'] = mode_mb.menu
mode_mb.menu.add_radiobutton(label="Walk-forward Validation", variable=mode_var, value="Walk-forward Validation")
mode_mb.menu.add_radiobutton(label="Standard Split", variable=mode_var, value="Standard Split")

Label(root,text="Select Crop").pack()
crop_combo = ttk.Combobox(root, values=["Australian Rice","Wheat","Corn"], state="readonly", width=20)
crop_combo.pack()

Label(root,text="Fertilizer Amount").pack()
fert_spin = Spinbox(root, from_=0, to=500, increment=1, width=10)
fert_spin.pack()

Label(root,text="Select Farm Region").pack()
list_frame = Frame(root)
list_frame.pack()
region_scroll = Scrollbar(list_frame, orient="vertical")
region_listbox = Listbox(list_frame, yscrollcommand=region_scroll.set, height=5, width=30)
region_scroll.config(command=region_listbox.yview)
region_scroll.pack(side="right", fill="y")
region_listbox.pack(side="left", fill=BOTH)
regions = ["New South Wales", "Queensland", "Victoria", "South Australia", "Western Australia"]
for r in regions:
    region_listbox.insert(END, r)

def predict_yield():
    crop = crop_combo.get()
    validation_mode = mode_var.get()
    fert_val = fert_spin.get()
    selected_region = region_listbox.curselection()

    if crop == "" or fert_val == "" or not selected_region:
        messagebox.showerror("Error", "Please complete all selections and inputs.")
        return
    try:
        fertilizer = float(fert_val)
    except ValueError:
        messagebox.showerror("Error", "Fertilizer amount must be a number.")
        return

    region = region_listbox.get(selected_region)

    if crop == "Australian Rice":
        base_yield = 8500
    elif crop == "Wheat":
        base_yield = 6000
    else:
        base_yield = 4500

    predicted_yield = base_yield + (fertilizer * 15)

    if region == "New South Wales":
        predicted_yield = predicted_yield * 1.05

    result = (
        "Crop:" + crop + "\n" +
        "Region:" + region + "\n" +
        "Validation Mode:" + validation_mode + "\n" +
        "Applied Fertilizer:" + str(fertilizer) + "kg/ha" + "\n" +
        "Predicted Yield:" + str(round(predicted_yield, 2)) + "kg/ha"
    )
    messagebox.showinfo("Yield Prediction Result", result)

def clear_fields():
    crop_combo.set("")
    fert_spin.delete(0, END)
    fert_spin.insert(0, "0")
    region_listbox.selection_clear(0, END)
    mode_var.set("Walk-forward Validation")

Button(root, text="Predict Yield", command=predict_yield, width=20).pack()
Button(root, text="Clear", command=clear_fields, width=20).pack()

root.mainloop()