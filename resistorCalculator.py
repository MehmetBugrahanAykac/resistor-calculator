import tkinter as tk
from tkinter import ttk
from tkinter import N, S, E, W
from tkinter.ttk import Combobox, Label, Radiobutton, Button



root = tk.Tk()
root.title("Resistor Calculator")
root.geometry("800x600")


def updateLayout(event):
    bandNumberSelected = bandNumberSelection.get()
    if bandNumberSelected == "3 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        firstBandColorCombobox.grid(row=1, column=1, padx=12, pady=20, sticky=E)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        secondBandColorCombobox.grid(row=2, column=1, padx=12, pady=20, sticky=E)
        thirdBandColorLabel.grid_forget()
        thirdBandColorCombobox.grid_forget()
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        multiplierColorCombobox.grid(row=4, column=1, padx=12, pady=20, sticky=E)
        toleranceColorLabel.grid_forget()
        toleranceColorCombobox.grid_forget()
        tCRColorLabel.grid_forget()
        tCRColorCombobox.grid_forget()
    elif bandNumberSelected == "4 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        firstBandColorCombobox.grid(row=1, column=1, padx=12, pady=20, sticky=E)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        secondBandColorCombobox.grid(row=2, column=1, padx=12, pady=20, sticky=E)
        thirdBandColorLabel.grid_forget()
        thirdBandColorCombobox.grid_forget()
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        multiplierColorCombobox.grid(row=4, column=1, padx=12, pady=20, sticky=E)
        toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorCombobox.grid(row=5, column=1, padx=12, pady=20, sticky=E)
        tCRColorLabel.grid_forget()
        tCRColorCombobox.grid_forget()
    elif bandNumberSelected == "5 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        firstBandColorCombobox.grid(row=1, column=1, padx=12, pady=20, sticky=E)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        secondBandColorCombobox.grid(row=2, column=1, padx=12, pady=20, sticky=E)
        thirdBandColorLabel.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
        thirdBandColorCombobox.grid(row=3, column=1, padx=12, pady=20, sticky=E)
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        multiplierColorCombobox.grid(row=4, column=1, padx=12, pady=20, sticky=E)
        toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorCombobox.grid(row=5, column=1, padx=12, pady=20, sticky=E)
        tCRColorLabel.grid_forget()
        tCRColorCombobox.grid_forget()
    elif bandNumberSelected == "6 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        firstBandColorCombobox.grid(row=1, column=1, padx=12, pady=20, sticky=E)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        secondBandColorCombobox.grid(row=2, column=1, padx=12, pady=20, sticky=E)
        thirdBandColorLabel.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
        thirdBandColorCombobox.grid(row=3, column=1, padx=12, pady=20, sticky=E)
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        multiplierColorCombobox.grid(row=4, column=1, padx=12, pady=20, sticky=E)
        toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorCombobox.grid(row=5, column=1, padx=12, pady=20, sticky=E)
        tCRColorLabel.grid(row=6, column=0, padx=12,  pady=20, sticky=W)
        tCRColorCombobox.grid(row=6, column=1, padx=12, pady=20, sticky=E)
    else:
        print("Error: Invalid band number selection")


numberOfBandsList = ["3 Band", "4 Band", "5 Band", "6 Band"]
bandColorsList = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
multiplierColorsList = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white", "gold", "silver"]
toleranceColorsList = ["brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "gold", "silver"]
tCRColorsList = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey"]


Label(root, text="Number of Bands:").grid(row=0, column=0, padx=(12, 12), pady=10, sticky=W)

bandNumberSelection = Combobox(root, values=numberOfBandsList, state="readonly", width=15)
bandNumberSelection.bind("<<ComboboxSelected>>", updateLayout)
bandNumberSelection.grid(row=0, column=1, padx=0, pady=10)


firstBandColorLabel = Label(root, text="1st Band Color:")
firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
firstBandColorCombobox = Combobox(root, values=bandColorsList, state="readonly", width=10)
firstBandColorCombobox.current(0)
firstBandColorCombobox.grid(row=1, column=1, padx=12, pady=20, sticky=E)
firstBandColorCombobox.grid_forget()
firstBandColorLabel.grid_forget()


secondBandColorLabel = Label(root, text="2nd Band Color:")
secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
secondBandColorCombobox = Combobox(root, values=bandColorsList, state="readonly", width=10)
secondBandColorCombobox.current(0)
secondBandColorCombobox.grid(row=2, column=1, padx=12, pady=20, sticky=E)
secondBandColorCombobox.grid_forget()
secondBandColorLabel.grid_forget()


thirdBandColorLabel = Label(root, text="3rd Band Color:")
thirdBandColorLabel.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
thirdBandColorCombobox = Combobox(root, values=bandColorsList, state="readonly", width=10)
thirdBandColorCombobox.current(0)
thirdBandColorCombobox.grid(row=3, column=1, padx=12, pady=20, sticky=E)
thirdBandColorCombobox.grid_forget()
thirdBandColorLabel.grid_forget()


multiplierColorLabel = Label(root, text="Multiplier Color:")
multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
multiplierColorCombobox = Combobox(root, values=multiplierColorsList, state="readonly", width=10)
multiplierColorCombobox.current(0)
multiplierColorCombobox.grid(row=4, column=1, padx=12, pady=20, sticky=E)
multiplierColorCombobox.grid_forget()
multiplierColorLabel.grid_forget()


toleranceColorLabel = Label(root, text="Tolerance Color:")
toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
toleranceColorCombobox = Combobox(root, values=toleranceColorsList, state="readonly", width=10)
toleranceColorCombobox.current(0)
toleranceColorCombobox.grid(row=5, column=1, padx=12, pady=20, sticky=E)
toleranceColorCombobox.grid_forget()
toleranceColorLabel.grid_forget()


tCRColorLabel = Label(root, text="TCR Color:")
tCRColorLabel.grid(row=6, column=0, padx=12,  pady=20, sticky=W)
tCRColorCombobox = Combobox(root, values=tCRColorsList, state="readonly", width=10)
tCRColorCombobox.current(0)
tCRColorCombobox.grid(row=6, column=1, padx=12, pady=20, sticky=E)
tCRColorCombobox.grid_forget()
tCRColorLabel.grid_forget()


calculateButton = Button(root, text="Calculate")
calculateButton.grid(row=0, column=3, padx=20)

root.mainloop()