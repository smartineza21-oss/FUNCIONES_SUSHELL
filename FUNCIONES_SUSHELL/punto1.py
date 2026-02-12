import os
os.system("cls")

def conversion (celsius):
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin


temp_celsius = float(input("Ingrese la temperatura en grados Celsius: "))
temp_fahrenheit, temp_kelvin = conversion(temp_celsius)
print(f"Temperatura en Fahrenheit: {temp_fahrenheit}")
print(f"Temperatura en Kelvin: {temp_kelvin}")