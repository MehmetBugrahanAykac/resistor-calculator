import os
import sys
import tkinter as tk
from tkinter import ttk
from tkinter import W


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
    " 3 Band": {"digits": 2, "tolerance": 0.2, "has_tcr": False},
    " 4 Band": {"digits": 2, "tolerance": None, "has_tcr": False},
    " 5 Band": {"digits": 3, "tolerance": None, "has_tcr": False},
    " 6 Band": {"digits": 3, "tolerance": None, "has_tcr": True}
}



def resource_path(relative_path):
    """PyInstaller ile oluşturulan .exe içindeki dosya yolunu bulur."""
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)



def clear():
    answer_Label.config(text="Incomplete Resistor")
    range_Label.config(text="Incomplete Resistor")

    first_Band_Color_Selected_Value.set("None")
    second_Band_Color_Selected_Value.set("None")
    third_Band_Color_Selected_Value.set("None")
    multiplier_Band_Color_Value.set("None")
    tolerance_Band_Color_Value.set("None")
    temperature_Coefficient_Band_Color_Value.set("None")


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

    a = first_Band_Color_Selected_Value.get()
    b = second_Band_Color_Selected_Value.get()
    c = third_Band_Color_Selected_Value.get()
    d = multiplier_Band_Color_Value.get()
    e = tolerance_Band_Color_Value.get()
    f = temperature_Coefficient_Band_Color_Value.get()

    if bandNumberSelected == numberOfBandsList[0]:  # 3 Band Formula = (10a + b) x d ±20%
        if "None" in (a, b, d):
            answer_Label.config(text="Incomplete Resistor")
            range_Label.config(text="Incomplete Resistor")
        else:
            resistance = ((10*int(a) + int(b)) * float(d))
            tolerance = 0.2
            min_resistance = (resistance * (1-tolerance))
            max_resistance = (resistance * (1+tolerance))

            answer_Label.config(text=f"{ohm_format(resistance)}  ±{tolerance*100:g}%")
            range_Label.config(text=f"{ohm_format(min_resistance)} - {ohm_format(max_resistance)}")

    elif bandNumberSelected == numberOfBandsList[1]:  # 4 Band Formula = (10a + b) x d ±e%
        if "None" in (a, b, d, e):
            answer_Label.config(text="Incomplete Resistor")
            range_Label.config(text="Incomplete Resistor")
        else:
            resistance = ((10*int(a) + int(b)) * float(d))
            tolerance = float(e)
            min_resistance = (resistance * (1-tolerance))
            max_resistance = (resistance * (1+tolerance))

            answer_Label.config(text=f"{ohm_format(resistance)}  ±{float(e)*100:g}%")
            range_Label.config(text=f"{ohm_format(min_resistance)} - {ohm_format(max_resistance)}")

    elif bandNumberSelected == numberOfBandsList[2]:  # 5 Band Formula = (100a + 10b + c) x d ±e%
        if "None" in (a, b, c, d, e):
            answer_Label.config(text="Incomplete Resistor")
            range_Label.config(text="Incomplete Resistor")
        else:
            resistance = ((100*int(a) + 10*int(b) + int(c)) * float(d))
            tolerance = float(e)
            min_resistance = (resistance * (1-tolerance))
            max_resistance = (resistance * (1+tolerance))

            answer_Label.config(text=f"{ohm_format(resistance)}  ±{float(e)*100:g}%")
            range_Label.config(text=f"{ohm_format(min_resistance)} - {ohm_format(max_resistance)}")

    else: # 6 Band Formula = (100a + 10b + c) x d ±e%  f ppm/K
        if "None" in (a, b, c, d, e, f):
            answer_Label.config(text="Incomplete Resistor")
            range_Label.config(text="Incomplete Resistor")
        else:
            resistance = ((100*int(a) + 10*int(b) + int(c)) * float(d))
            tolerance = float(e)
            min_resistance = (resistance * (1-tolerance))
            max_resistance = (resistance * (1+tolerance))

            answer_Label.config(text=f"{ohm_format(resistance)}  ±{float(e)*100:g}% {int(f)}ppm/K")
            range_Label.config(text=f"{ohm_format(min_resistance)} - {ohm_format(max_resistance)}")



def updateLayout(event):

    bandNumberSelected = bandNumberSelection.get()

    # Reset all selections after band number change.
    first_Band_Color_Selected_Value.set("None")
    second_Band_Color_Selected_Value.set("None")
    third_Band_Color_Selected_Value.set("None")
    multiplier_Band_Color_Value.set("None")
    tolerance_Band_Color_Value.set("None")
    temperature_Coefficient_Band_Color_Value.set("None")

    answer_Label.config(text="Incomplete Resistor")
    range_Label.config(text="Incomplete Resistor")

    # Show or hide each group (label + radiobuttons) according to the band table.
    for group_name, visible in layout_information_dictionary[bandNumberSelected].items():
        label, buttons = group_widgets[group_name]
        for widget in [label] + buttons:
            if visible:
                widget.grid()
            else:
                widget.grid_remove()


# GUI
root = tk.Tk()
root.iconbitmap(resource_path("images/app_image.ico"))
root.title("Resistor Calculator")
root.geometry("1075x320")
root.resizable(width=False, height=False)

# Selections | (value="None") -> to set value to None 
first_Band_Color_Selected_Value = tk.StringVar(value="None")
second_Band_Color_Selected_Value = tk.StringVar(value="None")
third_Band_Color_Selected_Value = tk.StringVar(value="None")
multiplier_Band_Color_Value = tk.StringVar(value="None")
tolerance_Band_Color_Value = tk.StringVar(value="None")
temperature_Coefficient_Band_Color_Value = tk.StringVar(value="None")

# Radiobutton groups
first_Band_Color_Selected_Group = []
second_Band_Color_Selected_Group = []
third_Band_Color_Selected_Group = []
multiplier_Band_Color_Group = []
tolerance_Band_Color_Group = []
temperature_Coefficient_Band_Color_Group = []

# Layout
number_Of_Bands_Label = tk.Label(root, text="Number of Bands:", width=25)
number_Of_Bands_Label.grid(row=0, column=0)

bandNumberSelection = ttk.Combobox(root, values=numberOfBandsList, state="readonly", width=9)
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

reset_button = tk.Button(root, text="Clear", width=7, relief="raised", borderwidth=4, command=clear)
reset_button.grid(row=0, column=10, padx=5)


first_Band_Color_Label = tk.Label(text="1st Band Color:", width=25, anchor=W, background="#36CC95")
first_Band_Color_Label.grid(row=1, column=0, padx=5, pady=10)
for column_index, (dict_key, dict_value) in enumerate(bandColorsDictionary.items()):
    band_Color_Radiobuttons = tk.Radiobutton(
        root,
        text=dict_key,
        variable=first_Band_Color_Selected_Value,
        value=dict_value,
        width=7,
        background=dict_key,
        selectcolor="#A7F3D0",
        activebackground=dict_key,
        indicatoron=False,
        relief="raised",
        borderwidth=4,
        command=calculation
    )
    if dict_key in ("black", "brown", "blue"):
        band_Color_Radiobuttons.config(foreground="white")
    else:
        band_Color_Radiobuttons.config(foreground="black")
    band_Color_Radiobuttons.grid(row=1, column=column_index+1, sticky=W, padx=5)
    first_Band_Color_Selected_Group.append(band_Color_Radiobuttons)

second_Band_Color_Label = tk.Label(text="2nd Band Color:", width=25, anchor=W, background="#36CC95")
second_Band_Color_Label.grid(row=2, column=0, padx=5, pady=10)
for column_index, (dict_key, dict_value) in enumerate(bandColorsDictionary.items()):
    band_Color_Radiobuttons = tk.Radiobutton(
        root,
        text=dict_key,
        variable=second_Band_Color_Selected_Value,
        value=dict_value,
        width=7,
        background=dict_key,
        selectcolor="#A7F3D0",
        activebackground=dict_key,
        indicatoron=False,
        relief="raised",
        borderwidth=4,
        command=calculation
    )
    if dict_key in ("black", "brown", "blue"):
            band_Color_Radiobuttons.config(foreground="white")
    else:
        band_Color_Radiobuttons.config(foreground="black")
    band_Color_Radiobuttons.grid(row=2, column=column_index+1, sticky=W, padx=5)
    second_Band_Color_Selected_Group.append(band_Color_Radiobuttons)

third_Band_Color_Label = tk.Label(text="3rd Band Color:", width=25, anchor=W, background="#36CC95")
third_Band_Color_Label.grid(row=3, column=0, padx=5, pady=10)
for column_index, (dict_key, dict_value) in enumerate(bandColorsDictionary.items()):
    band_Color_Radiobuttons = tk.Radiobutton(
        root,
        text=dict_key,
        variable=third_Band_Color_Selected_Value,
        value=dict_value,
        width=7,
        background=dict_key,
        selectcolor="#A7F3D0",
        activebackground=dict_key,
        indicatoron=False,
        relief="raised",
        borderwidth=4,
        command=calculation
    )
    if dict_key in ("black", "brown", "blue"):
            band_Color_Radiobuttons.config(foreground="white")
    else:
        band_Color_Radiobuttons.config(foreground="black")
    band_Color_Radiobuttons.grid(row=3, column=column_index+1, sticky=W, padx=5)
    third_Band_Color_Selected_Group.append(band_Color_Radiobuttons)

multiplier_Band_Color_Label = tk.Label(text="Multiplier Color:", width=25, anchor=W, background="#36CC95")
multiplier_Band_Color_Label.grid(row=4, column=0, padx=5, pady=10)
for column_index, (dict_key, dict_value) in enumerate(multiplierColorsDictionary.items()):
    band_Color_Radiobuttons = tk.Radiobutton(
        root,
        text=dict_key,
        variable=multiplier_Band_Color_Value,
        value=dict_value,
        width=7,
        background=dict_key,
        selectcolor="#A7F3D0",
        activebackground=dict_key,
        indicatoron=False,
        relief="raised",
        borderwidth=4,
        command=calculation
        )
    if dict_key in ("black", "brown", "blue"):
            band_Color_Radiobuttons.config(foreground="white")
    else:
        band_Color_Radiobuttons.config(foreground="black")
    band_Color_Radiobuttons.grid(row=4, column=column_index+1, sticky=W, padx=5)
    multiplier_Band_Color_Group.append(band_Color_Radiobuttons)

tolerance_Band_Color_Label = tk.Label(text="Tolerance Color:", width=25, anchor=W, background="#36CC95")
tolerance_Band_Color_Label.grid(row=5, column=0, padx=5, pady=10)
shift = 2
for column_index, (dict_key, dict_value) in enumerate(toleranceColorsDictionary.items()):
    band_Color_Radiobuttons = tk.Radiobutton(
        root,
        text=dict_key,
        variable=tolerance_Band_Color_Value,
        value=dict_value,
        width=7,
        background=dict_key,
        selectcolor="#A7F3D0",
        activebackground=dict_key,
        indicatoron=False,
        relief="raised",
        borderwidth=4,
        command=calculation
        )
    if dict_key in ("black", "brown", "blue"):
            band_Color_Radiobuttons.config(foreground="white")
    else:
        band_Color_Radiobuttons.config(foreground="black")
    band_Color_Radiobuttons.grid(row=5, column=column_index+shift, sticky=W, padx=5)
    tolerance_Band_Color_Group.append(band_Color_Radiobuttons)
    if dict_key == "grey":
        shift += 1

temperature_Coefficient_Band_Color_Label = tk.Label(text="Temperature Coefficient Color:", width=25, anchor=W, background="#36CC95")
temperature_Coefficient_Band_Color_Label.grid(row=6, column=0, padx=5, pady=10)
for column_index, (dict_key, dict_value) in enumerate(temperatureCoefficientColorDictionary.items()):
    band_Color_Radiobuttons = tk.Radiobutton(
        root,
        text=dict_key,
        variable=temperature_Coefficient_Band_Color_Value,
        value=dict_value,
        width=7,
        background=dict_key,
        selectcolor="#A7F3D0",
        activebackground=dict_key,
        indicatoron=False,
        relief="raised",
        borderwidth=4,
        command=calculation
        )
    if dict_key in ("black", "brown", "blue"):
            band_Color_Radiobuttons.config(foreground="white")
    else:
        band_Color_Radiobuttons.config(foreground="black")
    band_Color_Radiobuttons.grid(row=6, column=column_index+1, sticky=W, padx=5)
    temperature_Coefficient_Band_Color_Group.append(band_Color_Radiobuttons)
    

# Group name -> (label, radiobutton list). Must come after all groups are built.
group_widgets = {
    "first_Band_Color_Selected_Group": (first_Band_Color_Label, first_Band_Color_Selected_Group),
    "second_Band_Color_Selected_Group": (second_Band_Color_Label, second_Band_Color_Selected_Group),
    "third_Band_Color_Selected_Group": (third_Band_Color_Label, third_Band_Color_Selected_Group),
    "multiplier_Band_Color_Group": (multiplier_Band_Color_Label, multiplier_Band_Color_Group),
    "tolerance_Band_Color_Group": (tolerance_Band_Color_Label, tolerance_Band_Color_Group),
    "temperature_Coefficient_Band_Color_Group": (temperature_Coefficient_Band_Color_Label, temperature_Coefficient_Band_Color_Group),
}


root.mainloop()
