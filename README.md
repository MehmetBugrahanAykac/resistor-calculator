# Resistor Calculator

A simple desktop app that calculates the resistance value of a resistor from its color bands. Built with Python and tkinter.

<img width="1076" height="351" alt="image" src="https://github.com/user-attachments/assets/6d8f73a8-da8d-44e4-880d-7306693e06b8" />

## Download

Download `Resistor Calculator.exe` from the [Releases](../../releases) page and double-click to run. No Python needed (Windows only).

## Features

- Supports 3, 4, 5 and 6 band resistors
- Shows the resistance value with the tolerance
- Shows the minimum and maximum resistance range
- Shows the temperature coefficient (ppm/K) for 6 band resistors
- Displays values in Ω, kΩ, MΩ and GΩ

## How to use

1. Select the number of bands.
2. Click the colors of each band, from left to right.
3. The result appears at the top: "Answer" shows the value and tolerance, "Range" shows the minimum and maximum values.

The result says "Incomplete Resistor" until every visible band has a color.
Changing the number of bands resets all selections.

Band order:

| Bands | Order |
|---|---|
| 3 | 1st digit, 2nd digit, multiplier (tolerance is always ±20%) |
| 4 | 1st digit, 2nd digit, multiplier, tolerance |
| 5 | 1st digit, 2nd digit, 3rd digit, multiplier, tolerance |
| 6 | 1st digit, 2nd digit, 3rd digit, multiplier, tolerance, temperature coefficient |

## Running from source

You need Python 3 with tkinter. Tkinter comes with the standard Python installers on Windows and macOS. On some Linux distributions you need to install it separately (for example `sudo apt install python3-tk` on Debian/Ubuntu).

    python resistorCalculator.py

## Known limitations

- Values just below a unit boundary can be shown with the lower unit, for example 999999 Ω is displayed as "1000 kΩ" instead of "1 MΩ" and 999999999 Ω is displayed as "1000 MΩ" instead of "1 GΩ".

## License

MIT, see the [LICENSE](LICENSE) file.
