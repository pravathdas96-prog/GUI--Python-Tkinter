from tkinter import *
from tkinter.ttk import Combobox

root = Tk()
root.title("Smart Farm Irrigation Planner.")
root.geometry("500x500")

menubar = Menu(root)
file_menu = Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)
root.config(menu=menubar)



Label(root, text="Soil Type").pack()
Combobox(root,values=["Clay","Loam","Sandy"],state="readonly").pack()

Label(root, text="Soil Moisture").pack()
Spinbox(root,from_=0,to=100,state="readonly").pack()

Label(root, text="Crop Stage").pack()
frame = Frame(root)
frame.pack()
stage_scroll = Scrollbar(frame, orient="vertical")
stage_listbox = Listbox(frame,yscrollcommand=stage_scroll.set, height=5, width=30)
stage_scroll.config(command=stage_listbox.yview)
stage_scroll.pack(side="right", fill="y")
stage_listbox.pack(side="left", fill="y")
stages = ["Seedling","Vegetative","Flowering","Yielding"]
for stage in stages:
    stage_listbox.insert(END,stage)


Button(root, text="Plan Irrigation", command=plan_irrigation, width=30).pack()
Button(root, text="Clear", command=clear, width=30).pack()

root.mainloop()