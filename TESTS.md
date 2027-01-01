# Test cases

Run these by hand after every change to `calculation()` or `ohm_format()`.
Select the band count, click the colors in order (left to right), compare with the expected values.

| # | Bands | Colors (in order) | Expected answer | Expected range |
|---|---|---|---|---|
| 1 | 3 | red, red, orange | 22 kΩ ±20% | 17.6 kΩ - 26.4 kΩ |
| 2 | 4 | yellow, violet, red, gold | 4.7 kΩ ±5% | 4.465 kΩ - 4.935 kΩ |
| 3 | 5 | brown, black, black, orange, brown | 100 kΩ ±1% | 99 kΩ - 101 kΩ |
| 4 | 6 | brown, black, black, red, brown, red | 10 kΩ ±1% 50ppm/K | 9.9 kΩ - 10.1 kΩ |
| 5 | 5 | red, red, black, gold, brown | 22 Ω ±1% | 21.78 Ω - 22.22 Ω |
| 6 | 4 | black, brown, silver, silver | 0.01 Ω ±10% | 0.009 Ω - 0.011 Ω |
| 7 | 5 | yellow, violet, black, brown, grey | 4.7 kΩ ±0.01% | 4.6995 kΩ - 4.7005 kΩ |
| 8 | 5 | white, white, white, black, brown | 999 Ω ±1% | 989.01 Ω - 1.009 kΩ |
| 9 | 5 | brown, black, black, brown, brown | 1 kΩ ±1% | 990 Ω - 1.01 kΩ |

## Incomplete selection

Select 5 bands and pick only the first color.
Both "Result" and "Range" must show `Incomplete Resistor`.

## Known limitations

- Values just below a unit boundary can round up to 1000, for example 999999 Ω is shown as "1000 kΩ" instead of "1 MΩ".