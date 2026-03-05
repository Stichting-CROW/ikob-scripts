import csv
import os
import Routines
import numpy as np
from tkinter import filedialog


def inlezenfile(filenaam, aantal_lege_regels=0):
    uitvoerlijst = []
    with open(filenaam, "r") as csvfile:
        reader = csv.reader(csvfile, delimiter=";")
        for i in range(aantal_lege_regels):
            next(reader)
        for row in reader:
            uitvoerlijst.append(row)
    for i in range(len(uitvoerlijst)):
        for j in range(len(uitvoerlijst[0])):
            Tussenstring = uitvoerlijst[i][j].replace(",", ".")
            uitvoerlijst[i][j] = int(float(Tussenstring))
    return uitvoerlijst


Cordon = filedialog.askopenfilename(
    title="Selecteer de file met de cordonzones (0 als de zone buitenhet cordon ligt, 1 als hij erbuiten ligt)"
)
Cordon1 = Cordon.replace(".csv", "")
Cordonlijst = Routines.csvintlezen(Cordon1, aantal_lege_regels=0)
print(Cordonlijst)
Cordonbedragin = input("Wat is het inkomend cordonbedrag in eurocenten")
Cordonbedraguit = input("Wat is het cordonbedrag voor inwoners")
n = len(Cordonlijst)
Cordonmatrix = np.zeros((n, n))
for i in range(len(Cordonlijst)):
    for j in range(len(Cordonlijst)):
        if Cordonlijst[i] == 1 and Cordonlijst[j] == 0:
            Cordonmatrix[i][j] = Cordonbedraguit
        elif Cordonlijst[i] == 0 and Cordonlijst[j] == 1:
            Cordonmatrix[i][j] = Cordonbedragin
Cordonmatrix = np.round(Cordonmatrix).astype(int)

filename = Cordon.replace(".csv", "_XX_eurocentin_YY_eurocentbewoners")
filename = filename.replace("Cordon", "Cordonbeidekanten")
filename = filename.replace("XX", Cordonbedragin)
filename = filename.replace("YY", Cordonbedraguit)
fileout = os.path.join(f"{filename}")
Routines.csvwegschrijven(Cordonmatrix, fileout)
