import csv
import os
from tkinter import *
from tkinter import filedialog
import numpy as np


def inlezenfile(filenaam, aantal_lege_regels=0):
    uitvoerlijst = []
    with open(filenaam, 'r') as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        for i in range(aantal_lege_regels):
            next(reader)
        for row in reader:
            uitvoerlijst.append(row)
    for i in range(len(uitvoerlijst)):
        for j in range(len(uitvoerlijst[0])):
            Tussenstring = uitvoerlijst[i][j].replace(",", ".")
            uitvoerlijst[i][j] = int(float(Tussenstring))
    return uitvoerlijst

def zone_header(Omnummerset):
    return ["zone_" + str(i) for i in Omnummerset]

global _lastDir
_lastDir = os.getcwd()
initpath=_lastDir
Doeldirectory = filedialog.askdirectory(initialdir=initpath, title='Naar welke directory moet de uitvoer?')


print (Doeldirectory)

Omnummernaam=filedialog.askopenfilename(title='Selecteer de omnummer file')
Omnummernoncsv = Omnummernaam.replace('.csv', '')
Omnummerset=[]
Omnummertabel = inlezenfile(Omnummernoncsv, aantal_lege_regels=1)
num_zones=len(Omnummertabel)
for i in range(num_zones):
    Getal=Omnummertabel[i][0]
    Omnummerset.append(Getal)
print (Omnummernaam)inlezenfile
filelist=filedialog.askopenfilenames(title='Selecteer de lijst om te zetten matrices')
Jaren = ['2018','2030H','2040H','2040L']
jr = '2018'
Doorgaan = True
while Doorgaan:
    for Matrixnaam in filelist:
        if 'ov_afstand' not in Matrixnaam:
            Matrixnaam = Matrixnaam.replace('2018', jr)
        print(Matrixnaam)
        Matrixnoncsv=Matrixnaam.replace('.csv','')
        Matrixgewoon=inlezenfile(Matrixnoncsv)
        omnummermatrix=[]
        print('lengte omnummertabel is', (num_zones))

        for i in range(num_zones):
            omnummermatrix.append([])
            for j in range(num_zones):
                if Omnummertabel[i][1] > len(Matrixgewoon) or Omnummertabel[j][1] > len(Matrixgewoon):
                    omnummermatrix[i].append(9999)
                else:
                    omnummermatrix[i].append(Matrixgewoon[Omnummertabel[i][1]-1][Omnummertabel[j][1]-1])
        header=zone_header(Omnummerset)
        header.insert(0,"zonenummer")

        if 'afstand' in Matrixnaam:
            aspect = 'Afstand'
            if 'auto' in Matrixnaam:
                Vwijze = 'Auto'
                for i in range(num_zones):
                    for j in range(num_zones):
                        omnummermatrix[i][j] = int(round(omnummermatrix[i][j] / 1000, 0))
            elif 'ov' in Matrixnaam:
                Vwijze = 'OV'
            for i, rij in enumerate(omnummermatrix):
                rij.insert(0, Omnummerset[i])
            dagsoorten = {'Ochtendspits', 'Avondspits','Restdag'}
            for ds in dagsoorten:
                Bestemmingsdirectory = os.path.join(Doeldirectory, jr, 'skims', ds)
                os.makedirs(Bestemmingsdirectory, exist_ok=True)
                fileout = os.path.join(Bestemmingsdirectory, f'{Vwijze}_{aspect}')
                np.savetxt(fileout, omnummermatrix, fmt="%d", delimiter=",", header=",".join(header))
        else:
            aspect = 'Tijd'
            if 'auto' in Matrixnaam:
                Vwijze = 'Auto'
                for i, rij in enumerate(omnummermatrix):
                    rij.insert(0, Omnummerset[i])
                if 'ochtendspits' in Matrixnaam:
                    Bestemmingsdirectory = os.path.join(Doeldirectory, jr, 'skims', 'Ochtendspits')
                    os.makedirs(Bestemmingsdirectory, exist_ok=True)
                    fileout = os.path.join(Bestemmingsdirectory, f'{Vwijze}_Tijd')
                    np.savetxt(fileout, omnummermatrix, fmt="%d", delimiter=",", header=",".join(header))

            elif 'fiets' in Matrixnaam:
                Vwijze = 'Fiets'
                for i, rij in enumerate(omnummermatrix):
                    rij.insert(0, Omnummerset[i])
                if 'ochtendspits' in Matrixnaam:
                    dagsoorten = {'Ochtendspits', 'Restdag'}
                    for ds in dagsoorten:
                        Bestemmingsdirectory = os.path.join(Doeldirectory, jr, 'skims', ds)
                        os.makedirs(Bestemmingsdirectory, exist_ok=True)
                        fileout = os.path.join(Bestemmingsdirectory, f'{Vwijze}_Tijd')
                        np.savetxt(fileout, omnummermatrix, fmt="%d", delimiter=",", header=",".join(header))
            elif 'ov' in Matrixnaam:
                Vwijze = 'OV'
                if 'ochtendspits' in Matrixnaam:
                    dagsoorten = {'Ochtendspits', 'Restdag'}
                    for ds in dagsoorten:
                        Bestemmingsdirectory = os.path.join(Doeldirectory, jr, 'skims' , ds)
                        os.makedirs(Bestemmingsdirectory, exist_ok=True)
                        fileout = os.path.join(Bestemmingsdirectory, f'{Vwijze}_Tijd')
                        np.savetxt(fileout, omnummermatrix, fmt="%d", delimiter=",", header=",".join(header))
            if 'avondspits' in Matrixnaam:
                ds = 'Avondspits'
                Bestemmingsdirectory = os.path.join(Doeldirectory, jr, 'skims', ds)
                os.makedirs(Bestemmingsdirectory, exist_ok=True)
            elif 'freeflow' in Matrixnaam:
                ds = 'Restdag'
                Bestemmingsdirectory = os.path.join(Doeldirectory, jr,  'skims', ds)
                os.makedirs(Bestemmingsdirectory, exist_ok=True)
            fileout = os.path.join(Bestemmingsdirectory, f'{Vwijze}_Tijd')
            np.savetxt(fileout, omnummermatrix, fmt="%d", delimiter=",", header=",".join(header))
    if jr != '2040L':
        jr=Jaren[Jaren.index(jr)+1]
    else:
        Doorgaan=False
"""
for fn in filelist:
    hblijst = []
    aantal_lege_regels = 0
    with open ( fn, 'r' ) as csvfile:
        reader = csv.reader ( csvfile , delimiter = ';' )
        for i in range (aantal_lege_regels):
            next(reader)
        for row in reader:
            hblijst.append ( row )
    for i in range (len(hblijst)):
        for j in range (0,2):
            hblijst[i][j]=int(hblijst[i][j])
        Tussenstring = hblijst[i][2].replace(",",".")
        hblijst[i][2]=int(float(Tussenstring))
    print (hblijst)

    matrix = []
    herkomst = 1
    matrix.append([])
    counter = 1
    for i in range(len(hblijst)):
        if i == len (hblijst) - 1 and hblijst[i][0]!= hblijst[i][1]:
            matrix[herkomst-1].append (0)
        else:
            if hblijst[i][0]==herkomst:
                if hblijst[i][1]== counter:
                    matrix[herkomst-1].append(hblijst[i][2])
                else :
                    while counter < hblijst[i][1]:
                        if counter == hblijst[i][0]:
                            matrix[herkomst-1].append(0)
                        else:
                            matrix[herkomst-1].append(999999)
                        print (fn)
                        print ('herkomst is', herkomst)
                        counter +=1
                    matrix[herkomst-1].append(hblijst[i][2])
                counter +=1
            else:
                herkomst+=1
                matrix.append([])
                counter = 1
                if hblijst[i][1]== counter:
                    matrix[herkomst-1].append(hblijst[i][2])
                else :
                    while counter < hblijst[i][1]:
                        if counter == hblijst[i][0]:
                            matrix[herkomst-1].append(0)
                        else:
                            matrix[herkomst-1].append(999999)
                        print (fn)
                        print ('herkomst is', herkomst)
                        counter +=1
                    matrix[herkomst-1].append(hblijst[i][2])
                counter+=1

    print (matrix)
    filename = fn.replace('.csv','_matrix')
    fileout = os.path.join (f'{filename}')
    Routines.csvwegschrijven (matrix,fileout)

with open ( filenaam2, 'r' ) as csvfile:
    reader = csv.reader ( csvfile )
    row_count = sum ( 1 for row in reader )
uithblijst = []
tussenhblijst = []
if row_count == 1:
    tussenhblijst.append ( hblijst[0] )
    for elem in tussenhblijst[0]:
        uithblijst.append ( float(elem) )
else:
    for r in range ( 0, row_count - aantal_lege_regels ):
        tussenhblijst.append (hblijst[r])
        uithblijst.append ([])
        for elem in tussenhblijst[r]:
            uithblijst[r].append ( float (elem) )
return uithblijst
"""
