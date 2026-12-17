from tkinter import *
from tkinter import messagebox, filedialog
import PIL.Image
from PIL import ImageStat, ImageFilter
import os

leaf = Tk()
leaf.title("Plant Leaf Image Feature Extraction Tool")
leaf.geometry("485x595")
leaf.configure(bg="#F0FFF0")

target_leaf_file10 = ""
selected_mode_var10 = StringVar()
selected_mode_var10.set("Color Features")


def browse_file_action():
    global target_leaf_file10
    path = filedialog.askopenfilename()
    if path:
        ext = os.path.splitext(path)[1].lower()
        if ext in [".jpg", ".jpeg", ".png"]:
            target_leaf_file10 = path
            status_label_file.config(text=os.path.basename(path), fg="#3F704D")
        else:
            messagebox.showerror("Error", "Only JPG, JPEG, and PNG image files are allowed.")


def analyze_file_action():
    if target_leaf_file10 == "":
        messagebox.showerror("Error", "A plant leaf image must be selected before analysis.")
        return

    ext = os.path.splitext(target_leaf_file10)[1].lower()
    if ext not in [".jpg", ".jpeg", ".png"]:
        messagebox.showerror("Error", "Only JPG, JPEG, and PNG image files are allowed.")
        return

    image_opened = PIL.Image.open(target_leaf_file10)
    output_text_widget_box.delete("1.0", END)
    selected_mode = selected_mode_var10.get()
    out_data = ""

    gray_for_mask = image_opened.convert("L")
    bg_pixel = gray_for_mask.getpixel((2, 2))
    bg_val = bg_pixel[0] if isinstance(bg_pixel, tuple) else bg_pixel
    bg_num = 0.0 if bg_val is None else float(bg_val)

    if bg_num > 128:
        leaf_mask = gray_for_mask.point([255 if i < 225 else 0 for i in range(256)], mode="1")
    else:
        leaf_mask = gray_for_mask.point([255 if i > 25 else 0 for i in range(256)], mode="1")

    mask_l = leaf_mask.convert("L")

    if selected_mode == "Color Features":
        rgb_img = image_opened.convert("RGB")
        stats = ImageStat.Stat(rgb_img, mask=leaf_mask)

        mean_values = stats.mean if stats.mean else [0.0, 0.0, 0.0]

        avg_r = float(mean_values[0])
        avg_g = float(mean_values[1])
        avg_b = float(mean_values[2])

        if avg_g >= avg_r and avg_g >= avg_b:
            dom_color = "Green"
        elif avg_r >= avg_b:
            dom_color = "Red"
        else:
            dom_color = "Blue"

        out_data = (
                "Image Name: " + os.path.basename(target_leaf_file10) +
                "\nImage Resolution: " + str(image_opened.width) + " x " + str(image_opened.height) +
                "\nAverage Red (R) Value: " + str(round(avg_r, 2)) +
                "\nAverage Green (G) Value: " + str(round(avg_g, 2)) +
                "\nAverage Blue (B) Value: " + str(round(avg_b, 2)) +
                "\nDominant Color: " + dom_color
        )

    elif selected_mode == "Shape Features":
        bbox = leaf_mask.getbbox()
        if bbox:
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
        else:
            w, h = image_opened.width, image_opened.height

        aspect = w / h if h != 0 else 0

        area_stats = ImageStat.Stat(mask_l).sum
        area_sum = float(area_stats[0]) if area_stats else 0.0
        area = int(area_sum / 255.0)

        mask_edges = mask_l.filter(ImageFilter.FIND_EDGES)
        perimeter_stats = ImageStat.Stat(mask_edges).sum
        perimeter_sum = float(perimeter_stats[0]) if perimeter_stats else 0.0
        perimeter = int(perimeter_sum / 255.0)

        out_data = (
                "Leaf Width: " + str(w) + " px" +
                "\nLeaf Height: " + str(h) + " px" +
                "\nExact Leaf Area: " + str(area) + " sq px" +
                "\nLeaf Perimeter: " + str(perimeter) + " px" +
                "\nAspect Ratio: " + str(round(aspect, 2))
        )

    elif selected_mode == "Texture Features":
        gray_img = image_opened.convert("L")
        stats = ImageStat.Stat(gray_img, mask=leaf_mask)

        mean_values = stats.mean if stats.mean else [0.0]
        std_dev_list = stats.stddev if stats.stddev else [0.0]

        mean_int = float(mean_values[0])
        std_dev = float(std_dev_list[0])

        edges = gray_img.filter(ImageFilter.FIND_EDGES)
        masked_edges = PIL.Image.composite(edges, PIL.Image.new("L", edges.size, 0), mask_l)

        strong_edges = masked_edges.point([255 if i > 50 else 0 for i in range(256)])

        edge_stats = ImageStat.Stat(strong_edges).sum
        edge_sum = float(edge_stats[0]) if edge_stats else 0.0
        edge_px = int(edge_sum / 255.0)

        if std_dev < 25:
            cat = "Smooth"
        elif std_dev < 50:
            cat = "Moderate"
        else:
            cat = "Rough"

        out_data = (
                "Mean Intensity: " + str(round(mean_int, 2)) +
                "\nStandard Deviation: " + str(round(std_dev, 2)) +
                "\nEdge Pixel Count: " + str(edge_px) +
                "\nTexture Category: " + cat
        )

    output_text_widget_box.insert(END, out_data)


def clear_all_action():
    global target_leaf_file10
    target_leaf_file10 = ""
    status_label_file.config(text="No image selected", fg="#78866B")
    selected_mode_var10.set("Color Features")
    output_text_widget_box.delete("1.0", END)


Label(leaf, text="Plant Leaf Image Source", font=("Consolas", 10, "bold"), bg="#F0FFF0", fg="#1A2421").pack(
    pady=(10, 4))
status_label_file = Label(leaf, text="No image selected", fg="#78866B", bg="#F0FFF0", font=("Consolas", 9))
status_label_file.pack()
Button(leaf, text="Browse Image", command=browse_file_action, width=15, bg="#FFFFFF", fg="#1A2421", relief="groove",
       activebackground="#78866B").pack(pady=5)

Label(leaf, text="Select Feature Type", font=("Consolas", 10, "bold"), bg="#F0FFF0", fg="#1A2421").pack(pady=(10, 4))
Radiobutton(leaf, text="Color Features", variable=selected_mode_var10, value="Color Features", bg="#F0FFF0",
            fg="#1A2421", selectcolor="#FFFFFF", activebackground="#F0FFF0").pack()
Radiobutton(leaf, text="Shape Features", variable=selected_mode_var10, value="Shape Features", bg="#F0FFF0",
            fg="#1A2421", selectcolor="#FFFFFF", activebackground="#F0FFF0").pack()
Radiobutton(leaf, text="Texture Features", variable=selected_mode_var10, value="Texture Features", bg="#F0FFF0",
            fg="#1A2421", selectcolor="#FFFFFF", activebackground="#F0FFF0").pack()

actions_button_frame = Frame(leaf, bg="#F0FFF0")
actions_button_frame.pack(pady=10)

Button(actions_button_frame, text="Analyze", command=analyze_file_action, width=12, bg="#00A86B", fg="#FFFFFF",
       relief="flat", font=("Consolas", 9, "bold")).pack(side=LEFT, padx=5)
Button(actions_button_frame, text="Clear", command=clear_all_action, width=12, bg="#3F704D", fg="#FFFFFF",
       relief="flat", font=("Consolas", 9, "bold")).pack(side=LEFT, padx=5)

results_container_frame = Frame(leaf, bg="#1A2421", bd=1, relief="solid")
results_container_frame.pack(padx=10, pady=10, fill=BOTH, expand=True)

scrollbar_vertical_y = Scrollbar(results_container_frame)
scrollbar_vertical_y.pack(side=RIGHT, fill=Y)

output_text_widget_box = Text(results_container_frame, height=10, width=42, yscrollcommand=scrollbar_vertical_y.set,
                              font=("Consolas", 10), bg="#FFFFFF", fg="#1A2421", bd=0, highlightthickness=0)
output_text_widget_box.pack(side=LEFT, fill=BOTH, expand=True)

scrollbar_vertical_y.config(command=output_text_widget_box.yview)

leaf.mainloop()