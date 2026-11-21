imie = "Konrad"
wiek = 35
dni = wiek * 365
tygodni = dni//7
miesiecy = 12 * wiek

print("Hej,", imie)
print("Żyjesz około", dni, "dni")
print("Żyjesz około", tygodni, "tygodni")
print("Żyjesz około", miesiecy, "miesięcy")

import numpy as np
print("Dni w kolejnych latach:", np.array([30,35,40]) * 365)