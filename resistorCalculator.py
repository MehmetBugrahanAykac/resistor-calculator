import tkinter as tk
from tkinter import ttk
from tkinter import N, S, E, W
from tkinter.ttk import Combobox, Label



root = tk.Tk()
root.title("Resistor Calculator")
root.geometry("832x450")
root.resizable(width=False, height=False)


def calculateAnswer():

    answerLabel.config(foreground="yellow")
    bandNumberSelected = bandNumberSelection.get()
    a = firstBandColorCombobox.get()
    b = secondBandColorCombobox.get()
    c = thirdBandColorCombobox.get()
    d = multiplierColorCombobox.get()
    e = toleranceColorCombobox.get()
    f = tCRColorCombobox.get()

    if bandNumberSelected == "3 Band":

        # Formula = (10a + b) x c ±20%
        answer = ((bandColorsDictionary[a]*10 + bandColorsDictionary[b]) * multiplierColorsDictionary[d])
        answerLabel.config(text=f'{str(answer)}Ω ±20%')

    elif bandNumberSelected == "4 Band":

        # Formula = (10a + b) x c ±d%
        answer = ((bandColorsDictionary[a]*10 + bandColorsDictionary[b]) * multiplierColorsDictionary[d])
        answerLabel.config(text=f'{str(answer)}Ω ±{toleranceColorsDictionary[e]*100}%')

    elif bandNumberSelected == "5 Band":

        # Formula = (100a + 10b + c) x d ±e%
        answer = (bandColorsDictionary[a]*100 + bandColorsDictionary[b]*10 + bandColorsDictionary[c]) * multiplierColorsDictionary[d]
        answerLabel.config(text=f'{str(answer)}Ω ±{toleranceColorsDictionary[e]*100}%')

    elif bandNumberSelected == "6 Band":
        
        # Formula = (100a + 10b + c) x d ±e% f ppm/C
        answer = (bandColorsDictionary[a]*100 + bandColorsDictionary[b]*10 + bandColorsDictionary[c]) * multiplierColorsDictionary[d]
        answerLabel.config(text=f'{str(answer)}Ω ±{toleranceColorsDictionary[e]*100}%  {tCRColorsDictionary[f]}ppm/K')

    else: 
        answer = "Incorrect entry."
        answerLabel.config(text=f'{answer}')
        answerLabel.config(foreground="red")
        
def updateLayout(event):
    bandNumberSelected = bandNumberSelection.get()
    calculateButton.config(state="active")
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
    else:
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


numberOfBandsList = ["3 Band", "4 Band", "5 Band", "6 Band"]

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
    "black" : 10**0,
    "brown" : 10**1,
    "red" : 10**2,
    "orange" : 10**3,
    "yellow" : 10**4,
    "green" : 10**5,
    "blue" : 10**6,
    "violet" : 10**7,
    "grey" : 10**8,
    "white" : 10**9,
    "gold" : 10**-1,
    "silver" : 10**-2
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

tCRColorsDictionary = {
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


Label(root, text="Number of Bands:").grid(row=0, column=0, padx=(12, 12), pady=10, sticky=W)

bandNumberSelection = Combobox(root, values=numberOfBandsList, state="readonly", width=15)
bandNumberSelection.bind("<<ComboboxSelected>>", updateLayout)
bandNumberSelection.grid(row=0, column=1, padx=0, pady=10)

firstBandColorLabel = Label(root, text="1st Band Color:")
firstBandColorCombobox = Combobox(root, values=list(bandColorsDictionary.keys()), state="readonly", width=10)
firstBandColorCombobox.current(0)

secondBandColorLabel = Label(root, text="2nd Band Color:")
secondBandColorCombobox = Combobox(root, values=list(bandColorsDictionary.keys()), state="readonly", width=10)
secondBandColorCombobox.current(0)

thirdBandColorLabel = Label(root, text="3rd Band Color:")
thirdBandColorCombobox = Combobox(root, values=list(bandColorsDictionary.keys()), state="readonly", width=10)
thirdBandColorCombobox.current(0)

multiplierColorLabel = Label(root, text="Multiplier Color:")
multiplierColorCombobox = Combobox(root, values=list(multiplierColorsDictionary.keys()), state="readonly", width=10)
multiplierColorCombobox.current(0)

toleranceColorLabel = Label(root, text="Tolerance Color:")
toleranceColorCombobox = Combobox(root, values=list(toleranceColorsDictionary.keys()), state="readonly", width=10)
toleranceColorCombobox.current(0)

tCRColorLabel = Label(root, text="TCR Color:")
tCRColorCombobox = Combobox(root, values=list(tCRColorsDictionary.keys()), state="readonly", width=10)
tCRColorCombobox.current(0)

calculateButton = tk.Button(root, text="Calculate", command=calculateAnswer, state="disabled", relief="raised")
calculateButton.grid(row=0, column=3, padx=100)

answerLabel = Label(root, text="                        ", font=("Arial", 20), background="grey")
answerLabel.grid(row=1, column=3, padx=12, pady=20)

root.mainloop()
