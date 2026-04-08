import csv
import os
import numpy as np
from tkinter import filedialog


def inlezenfile(filenaam, aantal_lege_regels=1):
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


filelist = filedialog.askopenfilenames(title="Selecteer de HB_lijst")
for HBnaaml in filelist:
    HBnaam = HBnaaml.replace(".csv", "")
    hblijst = inlezenfile(HBnaam, aantal_lege_regels=1)

    Afstandmatrix = []
    Afstandmatrix.append([])
    tellerherkomst = 1
    tellerbestemming = 1
    for i in range(len(hblijst)):
        if tellerbestemming == tellerherkomst:
            Afstandmatrix[tellerherkomst - 1].append(0)
            tellerbestemming += 1
            Afstandmatrix[tellerherkomst - 1].append(round(hblijst[i][2]))
        else:
            if hblijst[i][0] != tellerherkomst:
                Afstandmatrix.append([])
                tellerherkomst += 1
                tellerbestemming = 1
                Afstandmatrix[tellerherkomst - 1].append(round(hblijst[i][2]))
            else:
                Afstandmatrix[tellerherkomst - 1].append(round(hblijst[i][2]))
        tellerbestemming += 1
    Afstandmatrix[tellerherkomst - 1].append(0)
    filename = HBnaaml.replace(".csv", "matrix")
    fileout = os.path.join(f"{filename}")
    np.savetxt(fileout, Afstandmatrix, fmt="%d", delimiter=",")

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
    fileout = os.th.join (f'{filename}')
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
