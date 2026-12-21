from tkinter import *
from tkinter.ttk import *


root = Tk()
root.title("Resistor Calculator")
root.geometry("800x600")


def updateLayout(event):
    bandNumberSelected = bandNumberSelection.get()
    if bandNumberSelected == "3 Band":
        l1.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        l2.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        l3.grid_forget()
        l4.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        l5.grid_forget()
        l6.grid_forget()
    elif bandNumberSelected == "4 Band":
        l1.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        l2.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        l3.grid_forget()
        l4.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        l5.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        l6.grid_forget()
    elif bandNumberSelected == "5 Band":
        l1.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        l2.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        l3.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
        l4.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        l5.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        l6.grid_forget()
    elif bandNumberSelected == "6 Band":
        l1.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        l2.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        l3.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
        l4.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        l5.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        l6.grid(row=6, column=0, padx=12,  pady=20, sticky=W)
    else:
        print("Error: Invalid band number selection")


numberOfBands = ["3 Band", "4 Band", "5 Band", "6 Band"]
bandColor = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
multiplierColor = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white", "gold", "silver"]
toleranceColor = ["brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "gold", "silver"]
temperatureCoefficientColor = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey"]


Label(root, text="Number of Bands:").grid(row=0, column=0, padx=(12, 12), pady=10, sticky=W)

bandNumberSelection = Combobox(root, values=numberOfBands, state="readonly", width=10)
bandNumberSelection.bind("<<ComboboxSelected>>", updateLayout)
bandNumberSelection.grid(row=0, column=1, padx=0, pady=10)


l1 = Label(root, text="1st Band Color:")
l1.grid(row=1, column=0, padx=12, pady=20, sticky=W)
l1.grid_forget()
l2 = Label(root, text="2nd Band Color:")
l2.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
l2.grid_forget()
l3 = Label(root, text="3rd Band Color:")
l3.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
l3.grid_forget()
l4 = Label(root, text="Multiplier Color:")
l4.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
l4.grid_forget()
l5 = Label(root, text="Tolerance Color:")
l5.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
l5.grid_forget()
l6 = Label(root, text="TCR Color:")
l6.grid(row=6, column=0, padx=12,  pady=20, sticky=W)
l6.grid_forget()


root.mainloop()