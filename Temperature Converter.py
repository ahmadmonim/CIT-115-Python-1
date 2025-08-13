# The purpose of this code is to convert the temperature from Celsius to Fahrenheit and from Fahrenheit to Celsius.

print("Welcome to Ahmad's Temperature Converter: ")
fTemperature = float(input("Enter a temperature: "))
sType = input("Is the temp F for Fahrenheit or C for Celsius? ")


if fTemperature > 212 and sType == "F":
    print("Temp cannot be > 212 F")
elif fTemperature < 212 and sType == "F":
    Celsius = (5.0 / 9) * (fTemperature - 32 )
    print(f"The Celsius equivalent is: {Celsius:,.1f} C")
elif fTemperature > 100 and sType == "C":
    print("Temp Cannot be > 100 C")
elif fTemperature < 100 and sType == "C":
    Fahrenheit = ((9.0 / 5.0) * fTemperature) + 32
    print(f"The Fahrenheit equivalent is: {Fahrenheit:,.1f} F")
else:
    print("You must enter a F or C")
    raise SystemExit