


# 1. Input:


nMERCURY = 0.38
nVENUS =	0.91
nMOON =	0.165
nMARS =	0.38
nJUPITER = 2.34
nSATURN = 0.93
nURANUS = 0.92
nNEPTUNE = 1.12
nPLUTO = 0.066


sName = input("What is your name: ")
sInput = input("What is your weight: ")

# 2. Convert:

nEarthWeight = float(sInput)


# 3. Calculate:
# Planet Weight = Earth Weight x Surface Gravity


print(sName + " here are your weights on our Solar System\'s planets: ")


# Mercury:
nComputedWeight = nEarthWeight* nMERCURY
print("Weight on Mercury:    " + format(nComputedWeight, "10.2f"))
  
# Venus:
nComputedWeight = nEarthWeight* nVENUS
print("Weight on Venus:      " + format(nComputedWeight, "10.2f"))

# Moon:
nComputedWeight = nEarthWeight* nMOON
print("Weight on our Moon:   " + format(nComputedWeight, "10.2f"))

# Mars:
nComputedWeight = nEarthWeight* nMARS
print("Weight on Mars:       " + format(nComputedWeight, "10.2f"))
  
# Jupiter:
nComputedWeight = nEarthWeight* nJUPITER
print("Weight on Jupiter:    " + format(nComputedWeight, "10.2f"))

# Saturn:
nComputedWeight = nEarthWeight* nSATURN
print("Weight on Saturn:     " + format(nComputedWeight, "10.2f"))

# Uranus:
nComputedWeight = nEarthWeight* nURANUS
print("Weight on Uranus:     " + format(nComputedWeight, "10.2f"))
  
# Neptune:
nComputedWeight = nEarthWeight* nNEPTUNE
print("Weight on Neptune:    " + format(nComputedWeight, "10.2f"))

# Pluto:
nComputedWeight = nEarthWeight* nPLUTO
print("Weight on Pluto:      " + format(nComputedWeight, "10.2f"))


