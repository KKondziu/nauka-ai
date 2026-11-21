imie = "Konrad"
wiek = 35
dni = wiek * 365
tygodni = dni//7

print("Cześć, ", imie)
print("Żyjesz około", dni, "dni")
print("Cześć, ", imie)
print("Żyjesz około", tygodni, "tygodni")

import numpy as np
print("Dni w kolejnych latach:", np.array([30,35,40]) * 365)