Toelichting fabriceren SEGS.

Uitgangspunt van de bestanden zijn de bestanden kwb-2022 nw en de bestanden genaamd arbeidsplaatsen18-40 en inwoners18-40 voor elk van de deelgebieden Noord, Oost, West en Zuid. 
In de kwb-2022 is voor elke buurt, wijk en gemeente de verdeling van inwoners over inkomensgroepen, de stedelijkheidsgraad, het aantal inwoners, daaruit af te leiden het aantal beroepsbevolking. 
De uiteindelijke totale database is te vinden in het bestand Alle_Zones_2030_2040.
De beroepsbevolking 2018 (of in dit geval 2022) is te halen uit de kwb-2020-nw (kwb staat voor kengetallen wijk en buurt). Voor het  arbeidsplaatsen voor 2018,2030 en 2040 en beroepsbevolking voor 2030 en 2040, moeten we de getallen die we hebben vanuit het NRM voor de deelgebieden vertalen naar de Wijken en Buurten. Dat doen we via de ID; ID staat voor een Zone in het NRM voor het betreffende deelgebied. 
We kijken in welke NRM-zone de centroïde van een (IKOB-)buurt ligt. Soms liggen er meerdere buurtcentroïde binnen een NRM-zone. De arbeidsplaatsen worden dan evenredig verdeeld over de betreffende buurten. Maar soms liggen er geen buurtcentroïdes binnen een NRM-zone. Dan kijken we in welke IKOB-buurt de centroïde van de NRM-zone ligt. De arbeidsplaatsen van die NRM-zone worden dan toegevoegd aan het aantal arbeidsplaatsen in de buurt, waarbinnen de NRM-centroïde valt. 
De verdeling van de arbeidsplaatsen over de inkomensgroepen, gebeurt via de toedeling in het bestand: Ralph_Sahar_CBS_buurten_met_banen_naar_opleidingsniveau (Ralph en Sahar (gemeente Amsterdam)  hebben voor heel Nederland de verdeling van arbeidsplaatsen naar opleidingsniveau bepaald voor 2016 op grond van de LISA-gegevens van dat jaar (recentere LISA-gegevens zijn erg kostbaar).
Voor het aantal inwoners en beroepsbevolking hebben we de gegevens van 2022 uit de Kengetallen voor wijken en buurten. Voor toekomstige jaren nemen we in principe de verhouding in toe- of afname van inwoners in 2030 en 2040 ten opzichte van 2018. Als er echter een nieuwe woonwijk wordt gebouwd, nemen we de aantallen van de nieuwe woonwijk.
Op die manier weten we van alle wijken en buurten de inwoners, beroepsbevolking en arbeidsplaatsen per inkomensgroep. Dat zit in de tabbladen voor Alle_Zones_2030_2040. 
Om de juiste SEGS w.b. Beroepsbevolking_inkomensklasse en Arbeidsplaatsen_inkomensklasse te bepalen gebruiken we het script Alle IKOB zones koppelen export.py
Dit bestand maakt deze files voor alle IKOB-zones aan, hierbij maken we gebruik van het bestand Zones_IKOBXX_Def, in mapje IKOBXX, waarbij XX het nummer is van het IKOB-gebied (01 t/m 26).
Om het Dataomzettingsscript te laten draaien, moet je eerst het bestand Zones_IKOB01_def aanwijzen en het tweede bestand waar hij naar vraagt moet het bestand Buurten_beroepsbevolking aangewezen worden. Nu maakt dit script voor alle IKOB-gebieden en voor alle jaren de bestanden Arbeidsplaatsen_inkomensgroep en Beroepsbevolking_inkomensgroep aan.
Dat bestand ziet er als volgt uit:
 
Zone,Arb_2018_laag,Arb_2018_middellaag,Arb_2018_middelhoog,Arb_2018_hoog
1,715,1060,1202,1277
2,1252,1754,1750,1610
3,660,1068,1222,1299
4,1113,1454,1359,1155
5,933,1090,860,543
6,345,527,626,697
7,2003,3711,4241,4415
.
.
.
etc.
Dus het is van belang om in het dataformat een verandering aan te brengen, waardoor als eerste getal het zonenummer wordt ingelezen.
