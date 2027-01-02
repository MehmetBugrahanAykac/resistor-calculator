import os
import sys
import tkinter as tk
from tkinter import ttk
from tkinter import W


# Theme Colors
color_mode = "light"
color_theme_dict = {
    "light" : {
        "text" : "#000000",
        "bg" : "#f0f0f0",
        "bg2" : "#d8d8d8"
    },
    "dark" : {
        "text" : "#ffffff",
        "bg" : "#0f0f0f",
        "bg2" : "#272727"
    }
}

# Constant Values
band_count_list = [
    "3 Band",
    "4 Band",
    "5 Band",
    "6 Band"
    ]
layout_information_dict = {
    "3 Band": {"first_band" : True,
                "second_band" : True, 
                "third_band" : False, 
                "multiplier_band" : True, 
                "tolerance_band" : False, 
                "temperature_band" : False}, 
    "4 Band": {"first_band" : True,
                "second_band" : True, 
                "third_band" : False, 
                "multiplier_band" : True, 
                "tolerance_band" : True, 
                "temperature_band" : False}, 
    "5 Band": {"first_band" : True,
                "second_band" : True, 
                "third_band" : True, 
                "multiplier_band" : True, 
                "tolerance_band" : True, 
                "temperature_band" : False}, 
    "6 Band": {"first_band" : True,
                "second_band" : True, 
                "third_band" : True, 
                "multiplier_band" : True, 
                "tolerance_band" : True, 
                "temperature_band" : True}
}
band_colors_dict = {
    "black" : 0,
    "brown" : 1,
    "red" : 2,
    "orange" : 3,
    "yellow" : 4,
    "green" : 5,
    "blue" : 6,
    "violet" : 7,
    "grey" : 8,
    "white" :9,
}
multiplier_colors_dict = {
    "black" : 1,
    "brown" : 10,
    "red" : 100,
    "orange" : 1000,
    "yellow" : 10000,
    "green" : 100000,
    "blue" : 1000000,
    "violet" : 10000000,
    "grey" : 100000000,
    "white" : 1000000000,
    "gold" : 0.1,
    "silver" : 0.01
}
tolerance_colors_dict = {
    "brown" : 0.0100,
    "red" : 0.0200,
    "orange" : 0.0005,
    "yellow" : 0.0002,
    "green" : 0.0050,
    "blue" : 0.0025,
    "violet" : 0.0010,
    "grey" : 0.0001,
    "gold" : 0.0500,
    "silver" : 0.1000
}
temperature_coefficient_colors_dict = {
    "black" : 250,
    "brown" : 100,
    "red" : 50,
    "orange" : 15,
    "yellow" : 25,
    "green" : 20,
    "blue" : 10,
    "violet" : 5,
    "grey" : 1
}
band_schematics_dict = {
    "3 Band": {"digits": 2, "tolerance": 0.2, "has_tcr": False},
    "4 Band": {"digits": 2, "tolerance": None, "has_tcr": False},
    "5 Band": {"digits": 3, "tolerance": None, "has_tcr": False},
    "6 Band": {"digits": 3, "tolerance": None, "has_tcr": True}
}



def resource_path(relative_path):
    """PyInstaller ile oluşturulan .exe içindeki dosya yolunu bulur."""
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)



def clear_color_selections():
    result_label.config(text="Incomplete Resistor")
    range_label.config(text="Incomplete Resistor")

    first_band_color_selected_value.set("")
    second_band_color_selected_value.set("")
    third_band_color_selected_value.set("")
    multiplier_band_color_selected_value.set("")
    tolerance_band_color_selected_value.set("")
    temperature_coefficient_band_color_selected_value.set("")


# Known limitations: 999999 -> "1000 kΩ" | 999999999 -> "1000 MΩ"
def ohm_format(ohm):
    if ohm >= 1_000_000_000:
        return f"{ohm / 1_000_000_000:.5g} GΩ"
    elif ohm >= 1_000_000:
        return f"{ohm / 1_000_000:.5g} MΩ"
    elif ohm >= 1_000:
        return f"{ohm / 1_000:.5g} kΩ"
    else:
        return f"{ohm:.5g} Ω"



def calculation():

    band_count_selection = band_count_combobox.get()
    config = band_schematics_dict[band_count_selection]

    first_band_input = first_band_color_selected_value.get()
    second_band_input = second_band_color_selected_value.get()
    third_band_input = third_band_color_selected_value.get()
    multiplier_band_input = multiplier_band_color_selected_value.get()
    tolerance_band_input = tolerance_band_color_selected_value.get()
    temperature_band_input = temperature_coefficient_band_color_selected_value.get()

    # How many digit bands this resistor has
    digits = [first_band_input, second_band_input, third_band_input][:config["digits"]]

    # Which color selections must be filled in
    needed = digits + [multiplier_band_input]
    if config["tolerance"] is None:
        needed.append(tolerance_band_input)
    if config["has_tcr"]:
        needed.append(temperature_band_input)

    # Stop if any required selection is missing
    if "" in needed:
        result_label.config(text="Incomplete Resistor")
        range_label.config(text="Incomplete Resistor")
        return

    # Build the number from the digits, then apply the multiplier
    number = 0
    for digit in digits:
        number = number * 10 + int(digit)
    resistance = number * float(multiplier_band_input)

    # Tolerance: fixed value from config or the selected color
    if config["tolerance"] is None:
        tolerance = float(tolerance_band_input)
    else:
        tolerance = config["tolerance"]

    # Range and labels
    min_resistance = resistance * (1 - tolerance)
    max_resistance = resistance * (1 + tolerance)

    answer_text = f"{ohm_format(resistance)}  ±{tolerance*100:g}%"
    if config["has_tcr"]:
        answer_text += f" {int(temperature_band_input)}ppm/K"

    result_label.config(text=answer_text)
    range_label.config(text=f"{ohm_format(min_resistance)} - {ohm_format(max_resistance)}")



def update_layout(event):

    band_count_selection = band_count_combobox.get()

    clear_color_selections()
    root.focus()

    # Show or hide each group (label + radiobuttons) according to the band table.
    for group_name, visible in layout_information_dict[band_count_selection].items():
        label, buttons = group_widgets[group_name]
        for widget in [label] + buttons:
            if visible:
                widget.grid()
            else:
                widget.grid_remove()



def create_radiobuttons(name, row, variable, group, colors, start_column=1):
    label = tk.Label(text=name, width=25, anchor=W, background=color_theme_dict["light"]["bg2"])
    label.grid(row=row, column=0, padx=5, pady=10)
    for column_index, (dict_key, dict_value) in enumerate(colors.items()):
        band_color_radiobuttons = tk.Radiobutton(
            root,
            text=dict_key,
            variable=variable,
            value=dict_value,
            width=7,
            background=dict_key,
            selectcolor="#A7F3D0",
            activebackground=dict_key,
            indicatoron=False,
            relief="raised",
            borderwidth=4,
            cursor="hand2",
            command=calculation
        )
        if dict_key in ("black", "brown", "blue"):
            band_color_radiobuttons.config(foreground="white")
        else:
            band_color_radiobuttons.config(foreground="black")
        if name == "Tolerance Color:" and dict_key == "gold":
            start_column += 1
        band_color_radiobuttons.grid(row=row, column=column_index+start_column, sticky=W, padx=5)
        group.append(band_color_radiobuttons)
    variable.trace_add("write", lambda *args: update_text_colors(variable, group))
    return label


    
def toggle_color_mode():
    global color_mode

    standard_widgets = [
                band_count_label,
                result_frame,
                result_label,
                range_frame,
                range_label,
                clear_button,
                theme_toggle_button
    
            ]
    
    band_label_widgets = [
                first_band_label,
                second_band_label,
                third_band_label,
                multiplier_band_label,
                tolerance_band_label,
                temperature_coefficient_band_label,
            ]

    if color_mode == "light": #Colors are for dark mode
        root.configure(background=color_theme_dict["dark"]["bg"])
        for widget in standard_widgets:
            widget.configure(foreground=color_theme_dict["dark"]["text"], background=color_theme_dict["dark"]["bg"])
        for widget in band_label_widgets:
            widget.configure(foreground=color_theme_dict["dark"]["text"], background=color_theme_dict["dark"]["bg2"])
        color_mode = "dark"
    else:
        root.configure(background=color_theme_dict["light"]["bg"])
        for widget in standard_widgets:
            widget.configure(foreground=color_theme_dict["light"]["text"], background=color_theme_dict["light"]["bg"])
        for widget in band_label_widgets:
            widget.configure(foreground=color_theme_dict["light"]["text"], background=color_theme_dict["light"]["bg2"])
        color_mode = "light"



def update_text_colors(variable, group):
    selected_value = variable.get()
    for button in group:
        is_selected = str(button.cget("value")) == selected_value
        color_name = button.cget("text")
        if is_selected:
            button.config(foreground="black")
        elif color_name in ("black", "brown", "blue"):
            button.config(foreground="white")
        else:
            button.config(foreground="black")
    


def copy_label(event):
    label = event.widget
    text_to_copy = label.cget("text")
    if text_to_copy in ("Incomplete Resistor", "Copied!"):
        return

    root.clipboard_clear()
    root.clipboard_append(text_to_copy)
    label.config(text="Copied!")
    root.after(1500, calculation)



# GUI
root = tk.Tk()
root.iconbitmap(resource_path("images/app_image.ico"))
root.title("Resistor Calculator")
root.geometry("1075x320")
root.resizable(width=False, height=False)


# Selections
first_band_color_selected_value = tk.StringVar()
second_band_color_selected_value = tk.StringVar()
third_band_color_selected_value = tk.StringVar()
multiplier_band_color_selected_value = tk.StringVar()
tolerance_band_color_selected_value = tk.StringVar()
temperature_coefficient_band_color_selected_value = tk.StringVar()

# Radiobutton groups
first_band_color_selected_group = []
second_band_color_selected_group = []
third_band_color_selected_group = []
multiplier_band_color_selected_group = []
tolerance_band_color_selected_group = []
temperature_coefficient_band_color_selected_group = []

# Layout
band_count_label = tk.Label(root, text="Number of Bands:", width=25)
band_count_label.grid(row=0, column=0)

band_count_combobox = ttk.Combobox(root, values=band_count_list, state="readonly",cursor="hand2", width=9)
band_count_combobox.current(3) # 0: 3 Band, 1: 4 Band, 2: 5 Band, 3: 6 Band
band_count_combobox.bind("<<ComboboxSelected>>", update_layout)
band_count_combobox.grid(row=0, column=1, pady=20, sticky=W)

result_frame = tk.LabelFrame(root, text="Result", labelanchor="nw")
result_frame.grid(row=0, column=4, columnspan=3, padx=5)

result_label = tk.Label(result_frame, text="Incomplete Resistor", font=("", 12, "bold"), width=20)
result_label.grid(columnspan=3, sticky=W)

range_frame = tk.LabelFrame(root, text="Range", labelanchor="nw")
range_frame.grid(row=0, column=7, columnspan=3, padx=5)

range_label = tk.Label(range_frame, text="Incomplete Resistor", font=("", 12, "bold"), width=20)
range_label.grid(columnspan=3, sticky=W)

for label in (result_label, range_label):
    label.config(cursor="hand2")
    label.bind("<Button-1>", copy_label)

clear_button = tk.Button(root, text="Clear", width=7, relief="raised", borderwidth=4, cursor="hand2", command=clear_color_selections)
clear_button.grid(row=0, column=10, padx=5)

theme_toggle_button = tk.Button(root, text="◐", relief="flat", borderwidth=2, font=("Century", 12, ""), compound="top", width=2, height=1, cursor="hand2", command=toggle_color_mode)
theme_toggle_button.grid(row=0, column=12, sticky="ne")


first_band_label = create_radiobuttons("1st Band Color:", 1, first_band_color_selected_value, first_band_color_selected_group, band_colors_dict)
second_band_label = create_radiobuttons("2nd Band Color:", 2, second_band_color_selected_value, second_band_color_selected_group, band_colors_dict)
third_band_label = create_radiobuttons("3rd Band Color:", 3, third_band_color_selected_value, third_band_color_selected_group, band_colors_dict)
multiplier_band_label = create_radiobuttons("Multiplier Color:", 4, multiplier_band_color_selected_value, multiplier_band_color_selected_group, multiplier_colors_dict)
tolerance_band_label = create_radiobuttons("Tolerance Color:", 5, tolerance_band_color_selected_value, tolerance_band_color_selected_group, tolerance_colors_dict, 2)
temperature_coefficient_band_label = create_radiobuttons("Temperature Coefficient Color:", 6, temperature_coefficient_band_color_selected_value, temperature_coefficient_band_color_selected_group, temperature_coefficient_colors_dict)
    

# Group name -> (label, radiobutton list). Must come after all groups are built.
group_widgets = {
    "first_band": (first_band_label, first_band_color_selected_group),
    "second_band": (second_band_label, second_band_color_selected_group),
    "third_band": (third_band_label, third_band_color_selected_group),
    "multiplier_band": (multiplier_band_label, multiplier_band_color_selected_group),
    "tolerance_band": (tolerance_band_label, tolerance_band_color_selected_group),
    "temperature_band": (temperature_coefficient_band_label, temperature_coefficient_band_color_selected_group),
}


root.mainloop() 
