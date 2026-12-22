from tkinter import *
from tkinter.ttk import *


root = Tk()
root.title("Resistor Calculator")
root.geometry("800x600")


def updateLayout(event):
    bandNumberSelected = bandNumberSelection.get()
    if bandNumberSelected == "3 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        thirdBandColorLabel.grid_forget()
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorLabel.grid_forget()
        tCRColorLabel.grid_forget()
    elif bandNumberSelected == "4 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        thirdBandColorLabel.grid_forget()
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        tCRColorLabel.grid_forget()
    elif bandNumberSelected == "5 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        thirdBandColorLabel.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        tCRColorLabel.grid_forget()
    elif bandNumberSelected == "6 Band":
        firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
        secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
        thirdBandColorLabel.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
        multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
        toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
        tCRColorLabel.grid(row=6, column=0, padx=12,  pady=20, sticky=W)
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


firstBandColorLabel = Label(root, text="1st Band Color:")
firstBandColorLabel.grid(row=1, column=0, padx=12, pady=20, sticky=W)
#firstBandColorCombobox = Combobox(firstBandColorLabel, values=bandColor)
#firstBandColorCombobox.grid(row=0, column=3, padx=12, pady=20, sticky=E)
firstBandColorLabel.grid_forget()


secondBandColorLabel = Label(root, text="2nd Band Color:")
secondBandColorLabel.grid(row=2, column=0, padx=12,  pady=20, sticky=W)
secondBandColorLabel.grid_forget()


thirdBandColorLabel = Label(root, text="3rd Band Color:")
thirdBandColorLabel.grid(row=3, column=0, padx=12,  pady=20, sticky=W)
thirdBandColorLabel.grid_forget()


multiplierColorLabel = Label(root, text="Multiplier Color:")
multiplierColorLabel.grid(row=4, column=0, padx=12,  pady=20, sticky=W)
multiplierColorLabel.grid_forget()


toleranceColorLabel = Label(root, text="Tolerance Color:")
toleranceColorLabel.grid(row=5, column=0, padx=12,  pady=20, sticky=W)
toleranceColorLabel.grid_forget()


tCRColorLabel = Label(root, text="TCR Color:")
tCRColorLabel.grid(row=6, column=0, padx=12,  pady=20, sticky=W)
tCRColorLabel.grid_forget()




root.mainloop()