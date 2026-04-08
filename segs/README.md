Explanation for producing SEGS.

All data needed to generate the SEGS data is located in the 'Databronnen SEGS' directory.
The starting point for the files are the files 'kwb-2022 nw.xlsx' and the files named 'arbeidsplaatsen18-40.xlsx' and 'inwoners18-40.xlsx' for each of the subareas Noord, Oost, West and Zuid. 
In 'kwb-2022 nw.xlsx', for each neighborhood, district and municipality, the distribution of residents over income groups, the degree of urbanization, the number of residents, and from that the number of the labor force can be derived. 

The final total database can be found in the file Alle_Zones_2030_2040.
The labor force in 2018 (or in this case 2022) can be taken from 'kwb-2020 nw.xlsx' (kwb stands for neighborhood and district key figures, or in dutch: kengetallen wijk en buurt). For jobs for 2018, 2030 and 2040 and labor force for 2030 and 2040, we must translate the figures we have from the NRM for the subareas to the districts and neighborhoods. We do that via the ID; ID stands for a Zone in the NRM for the relevant subarea. 
We look at which NRM zone the centroid of an (IKOB) neighborhood falls in. Sometimes multiple neighborhood centroids lie within an NRM zone. The jobs are then distributed proportionally across the relevant neighborhoods. But sometimes no neighborhood centroids lie within an NRM zone. Then we look at which IKOB neighborhood the centroid of the NRM zone falls in. The jobs of that NRM zone are then added to the number of jobs in the neighborhood in which the NRM centroid falls. 

The distribution of jobs over income groups is done via the allocation in the file: Ralph_Sahar_CBS_buurten_met_banen_naar_opleidingsniveau.xlsx (Ralph and Sahar (Municipality of Amsterdam) have determined for all of the Netherlands the distribution of jobs by education level for 2016 based on LISA data from that year (more recent LISA data is very expensive).
For the number of residents and labor force we use the 2022 data from the Key Figures for Neighborhoods and Districts. For future years we in principle take the ratio of increase or decrease in residents in 2030 and 2040 compared to 2018. If, however, a new residential area is built, we take the numbers of the new residential area.

That way we know, for all districts and neighborhoods, the residents, labor force and jobs per income group. This is in the tabs for Alle_Zones_2030_2040.xlsx. 
To determine the correct SEGS regarding Beroepsbevolking_inkomensklasse.xlsx and Arbeidsplaatsen_inkomensklasse.xlsx we use the script Alle IKOB zones koppelen export.py
This file creates these files for all IKOB zones, using the file Zones_IKOBXX_Def.xlsx, in the IKOBXX folder, where XX is the number of the IKOB area (01 to 26).
To run the data conversion script, you first need to select the file Zones_IKOB01_Def.xlsx and the second file it asks for should be the file Buurten_beroepsbevolking.xlsx. It then creates for all IKOB areas and for all years the files Arbeidsplaatsen_inkomensgroep.xlsx and Beroepsbevolking_inkomensgroep.xlsx.
That file looks as follows:
 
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

In `Databronnen SEGS compleet` you can find the all data sources for generating the SEGS data as well as the SEGS data itself.
