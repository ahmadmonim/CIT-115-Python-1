# The purpose of this code is to calculate the weight of a person on each Planet
# Constants
Mercury_Gravity = 0.38
Venus_Gravity = 0.91
Moon_Gravity = 0.165
Mars_Gravity = 0.38
Jupiter_Gravity = 2.34
Saturn_Gravity = 0.93
Uranus_Gravity = 0.92
Neptune_Gravity = 1.12
Pluto_Gravity = 0.066
Number_Format = "10,.2f"  # 10 positions with 2 decimal points

# Input
sName = input("What is the person's Name: ")
nWeight = float(input(f"What is {sName}'s weight on Earth: "))
# Calculations
print(f"{sName} here are your weights on our Solar System's planets: " )
WeightMercury = nWeight * Mercury_Gravity
print("Weight on Mercury:    "f"{WeightMercury:{Number_Format}}")

WeightVenus = nWeight * Venus_Gravity
print("Weight on Venus:      "f"{WeightVenus:{Number_Format}}")

WeightMoon = nWeight * Moon_Gravity
print("Weight on Moon:       "f"{WeightMoon:{Number_Format}}")

WeightMars = nWeight * Mars_Gravity
print("Weight on Mars:       "f"{WeightMars:{Number_Format}}")

WeightJupiter = nWeight * Jupiter_Gravity
print("Weight on Jupiter:    "f"{WeightJupiter:{Number_Format}}")

WeightSaturn = nWeight * Saturn_Gravity
print("Weight on Saturn:     "f"{WeightSaturn:{Number_Format}}")

WeightUranus = nWeight * Uranus_Gravity
print("Weight on Uranus:     "f"{WeightUranus:{Number_Format}}")

WeightNeptune = nWeight * Neptune_Gravity
print("Weight on Neptune:    "f"{WeightNeptune:{Number_Format}}")

WeightPluto = nWeight * Pluto_Gravity
print("Weight on Pluto:      "f"{WeightPluto:{Number_Format}}")