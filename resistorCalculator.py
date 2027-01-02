import os
import sys
import tkinter as tk
from tkinter import ttk
from tkinter import W


# Theme Colors
color_mode = "light"
color_theme_dictionary = {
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
numberOfBandsList = [
    "3 Band",
    "4 Band",
    "5 Band",
    "6 Band"
    ]
layout_information_dictionary = {
    "3 Band": {"first_Band_Color_Selected_Group" : True,
                "second_Band_Color_Selected_Group" : True, 
                "third_Band_Color_Selected_Group" : False, 
                "multiplier_Band_Color_Group" : True, 
                "tolerance_Band_Color_Group" : False, 
                "temperature_Coefficient_Band_Color_Group" : False}, 
    "4 Band": {"first_Band_Color_Selected_Group" : True,
                "second_Band_Color_Selected_Group" : True, 
                "third_Band_Color_Selected_Group" : False, 
                "multiplier_Band_Color_Group" : True, 
                "tolerance_Band_Color_Group" : True, 
                "temperature_Coefficient_Band_Color_Group" : False}, 
    "5 Band": {"first_Band_Color_Selected_Group" : True,
                "second_Band_Color_Selected_Group" : True, 
                "third_Band_Color_Selected_Group" : True, 
                "multiplier_Band_Color_Group" : True, 
                "tolerance_Band_Color_Group" : True, 
                "temperature_Coefficient_Band_Color_Group" : False}, 
    "6 Band": {"first_Band_Color_Selected_Group" : True,
                "second_Band_Color_Selected_Group" : True, 
                "third_Band_Color_Selected_Group" : True, 
                "multiplier_Band_Color_Group" : True, 
                "tolerance_Band_Color_Group" : True, 
                "temperature_Coefficient_Band_Color_Group" : True}
}
bandColorsDictionary = {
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
multiplierColorsDictionary = {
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
toleranceColorsDictionary = {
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
temperatureCoefficientColorDictionary = {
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
band_config = {
    "3 Band": {"digits": 2, "tolerance": 0.2, "has_tcr": False},
    "4 Band": {"digits": 2, "tolerance": None, "has_tcr": False},
    "5 Band": {"digits": 3, "tolerance": None, "has_tcr": False},
    "6 Band": {"digits": 3, "tolerance": None, "has_tcr": True}
}



def resource_path(relative_path):
    """PyInstaller ile oluşturulan .exe içindeki dosya yolunu bulur."""
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)



def clear():
    answer_Label.config(text="Incomplete Resistor")
    range_Label.config(text="Incomplete Resistor")

    first_Band_Color_Selected_Value.set("")
    second_Band_Color_Selected_Value.set("")
    third_Band_Color_Selected_Value.set("")
    multiplier_Band_Color_Value.set("")
    tolerance_Band_Color_Value.set("")
    temperature_Coefficient_Band_Color_Value.set("")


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

    bandNumberSelected = bandNumberSelection.get()
    config = band_config[bandNumberSelected]

    a = first_Band_Color_Selected_Value.get()
    b = second_Band_Color_Selected_Value.get()
    c = third_Band_Color_Selected_Value.get()
    d = multiplier_Band_Color_Value.get()
    e = tolerance_Band_Color_Value.get()
    f = temperature_Coefficient_Band_Color_Value.get()

    # How many digit bands this resistor has
    digits = [a, b, c][:config["digits"]]

    # Which color selections must be filled in
    needed = digits + [d]
    if config["tolerance"] is None:
        needed.append(e)
    if config["has_tcr"]:
        needed.append(f)

    # Stop if any required selection is missing
    if "" in needed:
        answer_Label.config(text="Incomplete Resistor")
        range_Label.config(text="Incomplete Resistor")
        return

    # Build the number from the digits, then apply the multiplier
    number = 0
    for digit in digits:
        number = number * 10 + int(digit)
    resistance = number * float(d)

    # Tolerance: fixed value from config or the selected color
    if config["tolerance"] is None:
        tolerance = float(e)
    else:
        tolerance = config["tolerance"]

    # Range and labels
    min_resistance = resistance * (1 - tolerance)
    max_resistance = resistance * (1 + tolerance)

    answer_text = f"{ohm_format(resistance)}  ±{tolerance*100:g}%"
    if config["has_tcr"]:
        answer_text += f" {int(f)}ppm/K"

    answer_Label.config(text=answer_text)
    range_Label.config(text=f"{ohm_format(min_resistance)} - {ohm_format(max_resistance)}")



def updateLayout(event):

    bandNumberSelected = bandNumberSelection.get()

    clear()
    root.focus()

    # Show or hide each group (label + radiobuttons) according to the band table.
    for group_name, visible in layout_information_dictionary[bandNumberSelected].items():
        label, buttons = group_widgets[group_name]
        for widget in [label] + buttons:
            if visible:
                widget.grid()
            else:
                widget.grid_remove()



def create_radiobuttons(text, row, variable, group, colors, start_column=1):
    label = tk.Label(text=text, width=25, anchor=W, background=color_theme_dictionary["light"]["bg2"])
    label.grid(row=row, column=0, padx=5, pady=10)
    for column_index, (dict_key, dict_value) in enumerate(colors.items()):
        band_Color_Radiobuttons = tk.Radiobutton(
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
            band_Color_Radiobuttons.config(foreground="white")
        else:
            band_Color_Radiobuttons.config(foreground="black")
        if text == "Tolerance Color:" and dict_key == "gold":
            start_column += 1
        band_Color_Radiobuttons.grid(row=row, column=column_index+start_column, sticky=W, padx=5)
        group.append(band_Color_Radiobuttons)
    return label


    
def toggle_color_mode():
    global color_mode

    standard_widgets = [
                number_Of_Bands_Label,
                answer_Name_Label_Frame,
                answer_Label,
                range_Name_Label_Frame,
                range_Label,
                clear_button,
                theme_button
    
            ]
    
    band_label_widgets = [
                first_Band_Color_Label,
                second_Band_Color_Label,
                third_Band_Color_Label,
                multiplier_Band_Color_Label,
                tolerance_Band_Color_Label,
                temperature_Coefficient_Band_Color_Label,
            ]

    if color_mode == "light": #Colors are for dark mode
        root.configure(background=color_theme_dictionary["dark"]["bg"])
        for widget in standard_widgets:
            widget.configure(foreground=color_theme_dictionary["dark"]["text"], background=color_theme_dictionary["dark"]["bg"])
        for widget in band_label_widgets:
            widget.configure(foreground=color_theme_dictionary["dark"]["text"], background=color_theme_dictionary["dark"]["bg2"])
        color_mode = "dark"
    else:
        root.configure(background=color_theme_dictionary["light"]["bg"])
        for widget in standard_widgets:
            widget.configure(foreground=color_theme_dictionary["light"]["text"], background=color_theme_dictionary["light"]["bg"])
        for widget in band_label_widgets:
            widget.configure(foreground=color_theme_dictionary["light"]["text"], background=color_theme_dictionary["light"]["bg2"])
        color_mode = "light"


# GUI
root = tk.Tk()
root.iconbitmap(resource_path("images/app_image.ico"))
root.title("Resistor Calculator")
root.geometry("1075x320")
root.resizable(width=False, height=False)


# Selections
first_Band_Color_Selected_Value = tk.StringVar()
second_Band_Color_Selected_Value = tk.StringVar()
third_Band_Color_Selected_Value = tk.StringVar()
multiplier_Band_Color_Value = tk.StringVar()
tolerance_Band_Color_Value = tk.StringVar()
temperature_Coefficient_Band_Color_Value = tk.StringVar()

# Radiobutton groups
first_Band_Color_Selected_Group = []
second_Band_Color_Selected_Group = []
third_Band_Color_Selected_Group = []
multiplier_Band_Color_Selected_Group = []
tolerance_Band_Color_Group = []
temperature_Coefficient_Band_Color_Selected_Group = []

# Layout
number_Of_Bands_Label = tk.Label(root, text="Number of Bands:", width=25)
number_Of_Bands_Label.grid(row=0, column=0)

bandNumberSelection = ttk.Combobox(root, values=numberOfBandsList, state="readonly",cursor="hand2", width=9)
bandNumberSelection.current(3) # 0: 3 Band, 1: 4 Band, 2: 5 Band, 3: 6 Band
bandNumberSelection.bind("<<ComboboxSelected>>", updateLayout)
bandNumberSelection.grid(row=0, column=1, pady=20, sticky=W)

answer_Name_Label_Frame = tk.LabelFrame(root, text="Result", labelanchor="nw")
answer_Name_Label_Frame.grid(row=0, column=4, columnspan=3, padx=5)

answer_Label = tk.Label(answer_Name_Label_Frame, text="Incomplete Resistor", font=("", 12, "bold"), width=20)
answer_Label.grid(columnspan=3, sticky=W)

range_Name_Label_Frame = tk.LabelFrame(root, text="Range", labelanchor="nw")
range_Name_Label_Frame.grid(row=0, column=7, columnspan=3, padx=5)

range_Label = tk.Label(range_Name_Label_Frame, text="Incomplete Resistor", font=("", 12, "bold"), width=20)
range_Label.grid(columnspan=3, sticky=W)

clear_button = tk.Button(root, text="Clear", width=7, relief="raised", borderwidth=4, cursor="hand2", command=clear)
clear_button.grid(row=0, column=10, padx=5)

theme_button = tk.Button(root, text="◐", relief="flat", borderwidth=2, font=("Century", 12, ""), compound="top", width=2, height=1, cursor="hand2", command=toggle_color_mode)
theme_button.grid(row=0, column=12, sticky="ne")


first_Band_Color_Label = create_radiobuttons("1st Band Color:", 1, first_Band_Color_Selected_Value, first_Band_Color_Selected_Group, bandColorsDictionary)
second_Band_Color_Label = create_radiobuttons("2nd Band Color:", 2, second_Band_Color_Selected_Value, second_Band_Color_Selected_Group, bandColorsDictionary)
third_Band_Color_Label = create_radiobuttons("3rd Band Color:", 3, third_Band_Color_Selected_Value, third_Band_Color_Selected_Group, bandColorsDictionary)
multiplier_Band_Color_Label = create_radiobuttons("Multiplier Color:", 4, multiplier_Band_Color_Value, multiplier_Band_Color_Selected_Group, multiplierColorsDictionary)
tolerance_Band_Color_Label = create_radiobuttons("Tolerance Color:", 5, tolerance_Band_Color_Value, tolerance_Band_Color_Group, toleranceColorsDictionary, 2)
temperature_Coefficient_Band_Color_Label = create_radiobuttons("Temperature Coefficient Color:", 6, temperature_Coefficient_Band_Color_Value, temperature_Coefficient_Band_Color_Selected_Group, temperatureCoefficientColorDictionary)
    

# Group name -> (label, radiobutton list). Must come after all groups are built.
group_widgets = {
    "first_Band_Color_Selected_Group": (first_Band_Color_Label, first_Band_Color_Selected_Group),
    "second_Band_Color_Selected_Group": (second_Band_Color_Label, second_Band_Color_Selected_Group),
    "third_Band_Color_Selected_Group": (third_Band_Color_Label, third_Band_Color_Selected_Group),
    "multiplier_Band_Color_Group": (multiplier_Band_Color_Label, multiplier_Band_Color_Selected_Group),
    "tolerance_Band_Color_Group": (tolerance_Band_Color_Label, tolerance_Band_Color_Group),
    "temperature_Coefficient_Band_Color_Group": (temperature_Coefficient_Band_Color_Label, temperature_Coefficient_Band_Color_Selected_Group),
}


root.mainloop() 
