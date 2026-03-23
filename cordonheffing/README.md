1. Working with a cordon charge.

The idea is that when a trip goes from an origin to a destination, an extra cost can be charged if the trip crosses the cordon. That matrix is created with the script `Cordonmatrix bouwen ander bedrag in dan uit.py`.
The script asks for an input CSV of the cordon that contains a 0 or a 1 for every zone in the model. The length of the array equals the number of zones. The value is 1 if the zone is inside the cordon and 0 if it is outside. An example is `Cordon Amsterdam.csv`.
Next, the script asks for the costs of entering and exiting the cordon, and then creates a matrix that looks like `Cordonbeidekanten Amsterdam_321_eurocentin_22_eurocentbewoners.csv`.
The resulting matrix at index i,j contains the cordon cost of traveling from zone i to zone j.
You then use this matrix as input in ikob as additional costs:

![example](image.png)

That is how it works.
