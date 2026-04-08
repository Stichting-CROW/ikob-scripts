import os
from tkinter import filedialog, messagebox
import pandas as pd
import numpy as np

global _lastDir
_lastDir = os.getcwd()
initpath=_lastDir

IKOBoverzichtnaam=filedialog.askopenfilename(title='Welk IKOB-overzichtsfile gaat het om?')

for i in range (1,27):
    if i<10:
        IKOBoverzichtnaamnw=IKOBoverzichtnaam.replace('01',f'0{i}')
    else:
        IKOBoverzichtnaamnw=IKOBoverzichtnaam.replace('01',f'{i}')
    print (IKOBoverzichtnaamnw)
    IKOBbase=pd.read_excel(IKOBoverzichtnaamnw)

    #Arbeidsplaatsenfile=filedialog.askopenfilename(title='Selecteer het bestand met arbeidsplaatsen naar inkomensklasse')
    #Beroepsbevolkingfile = filedialog.askopenfilename(title='Selecteer het bestand met beroepsbevolking naar inkomensklasse')

    #Arbeidsplaatsen = pd.read_csv(Arbeidsplaatsenfile)
    #Arbeidsplaatsen['Zone']=Arbeidsplaatsen.index + 1
    #BB = pd.read_csv(Beroepsbevolkingfile)
    #BB['Zone']=BB.index + 1

    print(IKOBbase)
    print(IKOBbase.dtypes)

    # Doel2 = Doelnaam.loc[Doelnaam["BU_CODE"]>"A"]
    #    Doel3 = Doel2.merge (Arbeidsplaatsen, on = 'Zone', how = 'left')
    # NewDoeldirectory= Doeldirectory.replace ('IKOB/', 'IKOB/RMP/')
    #os.makedirs (NewDoeldirectory, exist_ok=True)

    if i < 10:
        CBSoutnaam=IKOBoverzichtnaamnw.replace(f'IKOB0{i}/Zones_IKOB0{i}_Def.xlsx',f'IKOB0{i}/SEGS/CBS_autos_per_huishouden.csv')
        Stedoutnaam=IKOBoverzichtnaamnw.replace(f'IKOB0{i}/Zones_IKOB0{i}_Def.xlsx',f'IKOB0{i}/SEGS/Stedelijkheidsgraad.csv')
    else:
        CBSoutnaam=IKOBoverzichtnaamnw.replace(f'IKOB{i}/Zones_IKOB{i}_Def.xlsx',f'IKOB{i}/SEGS/CBS_autos_per_huishouden.csv')
        Stedoutnaam=IKOBoverzichtnaamnw.replace(f'IKOB{i}/Zones_IKOB{i}_Def.xlsx',f'IKOB{i}/SEGS/Stedelijkheidsgraad.csv')
    print(CBSoutnaam)
    print(Stedoutnaam)
    selected_columns_APH=IKOBbase[['Zone','CBS_Autobezit']]
    selected_columns_APH= np.round(selected_columns_APH).astype(int)
    selected_columns_STG=IKOBbase[['Zone','Stedelijkheidsgraad']]
    selected_columns_STG= np.round(selected_columns_STG).astype(int)
    selected_columns_APH.to_csv(CBSoutnaam, index=False)
    selected_columns_STG.to_csv(Stedoutnaam, index=False)  
