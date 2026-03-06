import os
from tkinter import filedialog
import pandas as pd
import numpy as np

global _lastDir
_lastDir = os.getcwd()
initpath = _lastDir

IKOBoverzichtnaam = filedialog.askopenfilename(
    title="Welk IKOB-overzichtsfile gaat het om?"
)
BuurtBBfilenaam = filedialog.askopenfilename(
    title="Selecteer de lijst met koppeling met buurten en Beroepsbevolking"
)
BuurtenBB = pd.read_excel(BuurtBBfilenaam)
Buurtarbfilenaam = BuurtBBfilenaam.replace("Beroepsbevolking", "Arbeidsplaatsen")
BuurtenArb = pd.read_excel(Buurtarbfilenaam)
WijkBBfilenaam = BuurtBBfilenaam.replace("Buurten", "Wijken")
WijkenBB = pd.read_excel(WijkBBfilenaam)
Wijkarbfilenaam = Buurtarbfilenaam.replace("Buurten", "Wijken")
WijkenArb = pd.read_excel(Wijkarbfilenaam)
for i in range(1, 27):
    if i < 10:
        IKOBoverzichtnaamnw = IKOBoverzichtnaam.replace("01", f"0{i}")
    else:
        IKOBoverzichtnaamnw = IKOBoverzichtnaam.replace("01", f"{i}")
    print(IKOBoverzichtnaamnw)
    IKOBbase = pd.read_excel(IKOBoverzichtnaamnw)
    IKOBrest = IKOBbase[IKOBbase["WK_CODE"].isna()]
    Jarenarb = ["2018", "2030H", "2040L", "2040H"]
    JarenBB = ["2030H", "2040L", "2040H"]
    Ink_groepen = ["laag", "middellaag", "middelhoog", "hoog"]
    for ink_groep in Ink_groepen:
        for Jaar in Jarenarb:
            IKOBrest[f"Arb_{Jaar}_{ink_groep}"] = IKOBrest[f"arb_{ink_groep}"]
        for Jaar in JarenBB:
            IKOBrest[f"BB_{Jaar}_{ink_groep}"] = IKOBrest[f"BB_{ink_groep}"]

    # Arbeidsplaatsenfile=filedialog.askopenfilename(title='Selecteer het bestand met arbeidsplaatsen naar inkomensklasse')
    # Beroepsbevolkingfile = filedialog.askopenfilename(title='Selecteer het bestand met beroepsbevolking naar inkomensklasse')

    # Arbeidsplaatsen = pd.read_csv(Arbeidsplaatsenfile)
    # Arbeidsplaatsen['Zone']=Arbeidsplaatsen.index + 1
    # BB = pd.read_csv(Beroepsbevolkingfile)
    # BB['Zone']=BB.index + 1

    print(IKOBbase)
    print(IKOBbase.dtypes)

    Buurt_BB = IKOBbase.merge(BuurtenBB, on="BU_CODE", how="inner")
    Buurt_BB_Arb = Buurt_BB.merge(BuurtenArb, on="BU_CODE", how="inner")
    IKOBbase_Wijk = IKOBbase[IKOBbase["BU_CODE"].isna()]
    print(IKOBbase_Wijk)
    Wijk_BB = IKOBbase_Wijk.merge(WijkenBB, on="WK_CODE", how="inner")
    Wijk_BB_Arb = Wijk_BB.merge(WijkenArb, on="WK_CODE", how="inner")
    Filenaam_Wijken = IKOBoverzichtnaam.replace("Def", "DefWijken")
    Wijk_BB_Arb.to_excel(Filenaam_Wijken, index=False)
    Buurten_en_Wijken = pd.concat([Buurt_BB_Arb, Wijk_BB_Arb, IKOBrest])
    for ink_groep in Ink_groepen:
        Buurten_en_Wijken[f"BB_2018_{ink_groep}"] = Buurten_en_Wijken[f"BB_{ink_groep}"]

    # Doel2 = Doelnaam.loc[Doelnaam["BU_CODE"]>"A"]
    #    Doel3 = Doel2.merge (Arbeidsplaatsen, on = 'Zone', how = 'left')
    # NewDoeldirectory= Doeldirectory.replace ('IKOB/', 'IKOB/RMP/')
    # os.makedirs (NewDoeldirectory, exist_ok=True)
    fileout = IKOBoverzichtnaamnw.replace("Def", "Def_allejaren")
    print(fileout)
    Buurten_en_Wijken.to_excel(fileout, index=False)
    for Jaar in Jarenarb:
        if i < 10:
            BBoutnaam = IKOBoverzichtnaamnw.replace(
                f"IKOB0{i}/Zones_IKOB0{i}_Def.xlsx",
                f"IKOB0{i}/SEGS/{Jaar}/Beroepsbevolking_inkomensklasse.csv",
            )
            Arboutnaam = IKOBoverzichtnaamnw.replace(
                f"IKOB0{i}/Zones_IKOB0{i}_Def.xlsx",
                f"IKOB0{i}/SEGS/{Jaar}/Arbeidsplaatsen_inkomensklasse.csv",
            )
        else:
            BBoutnaam = IKOBoverzichtnaamnw.replace(
                f"IKOB{i}/Zones_IKOB{i}_Def.xlsx",
                f"IKOB{i}/SEGS/{Jaar}/Beroepsbevolking_inkomensklasse.csv",
            )
            Arboutnaam = IKOBoverzichtnaamnw.replace(
                f"IKOB{i}/Zones_IKOB{i}_Def.xlsx",
                f"IKOB{i}/SEGS/{Jaar}/Arbeidsplaatsen_inkomensklasse.csv",
            )
        print(BBoutnaam)
        print(Arboutnaam)
        selected_columns_BB = Buurten_en_Wijken[
            [
                "Zone",
                f"BB_{Jaar}_laag",
                f"BB_{Jaar}_middellaag",
                f"BB_{Jaar}_middelhoog",
                f"BB_{Jaar}_hoog",
            ]
        ]
        selected_columns_BB = np.round(selected_columns_BB).astype(int)
        selected_columns_arb = Buurten_en_Wijken[
            [
                "Zone",
                f"Arb_{Jaar}_laag",
                f"Arb_{Jaar}_middellaag",
                f"Arb_{Jaar}_middelhoog",
                f"Arb_{Jaar}_hoog",
            ]
        ]
        selected_columns_arb = np.round(selected_columns_arb).astype(int)
        np.savetxt(BBoutnaam, selected_columns_BB, fmt="%d", delimiter=",")
        np.savetxt(Arboutnaam, selected_columns_arb, fmt="%d", delimiter=",")
