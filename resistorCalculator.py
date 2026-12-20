from tkinter import *
from tkinter.ttk import *


root = Tk()
root.title("Resistor Calculator")
root.geometry("800x600")


def updateLayout(event):
    bandNumberSelected = bandNumberSelection.get()
    print(bandNumberSelected)


numberOfBands = ["3 Band", "4 Band", "5 Band", "6 Band"]
bandColor = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
multiplierColor = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white", "gold", "silver"]
toleranceColor = ["brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "gold", "silver"]
temperatureCoefficientColor = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey"]


Label(root, text="Number of Bands:").grid(row=0, column=0, padx=(12, 0), pady=10)

bandNumberSelection = Combobox(root, values=numberOfBands, state="readonly")
bandNumberSelection.bind("<<ComboboxSelected>>", updateLayout)
bandNumberSelection.grid(row=0, column=1, padx=2, pady=10)


root.mainloop()