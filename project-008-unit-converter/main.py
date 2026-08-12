def kilometers_to_miles(kilometers):
    return kilometers*0.621371

def celcius_to_fahreinheit(celcius):
    return (celcius*9/5) + 32

def kilograms_to_pounds(kilograms):
    return kilograms*2.20462

while True:
    print("\n=== Unit Converter ===")
    print("1. Kilometers to Miles")
    print("2. Celcius to Fahrenheit")
    print("3. Kilograms to pounds")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        kilometers = float(input("Enter Kilometers"))
        miles = kilometers_to_miles(kilometers)

        print(f"{kilometers} km = {miles:.2f} miles")

    elif choice == "2":
        celcius = float(input("Enter Celcius: "))
        fahrenheit = celcius_to_fahreinheit(celcius)

        print(f"{celcius}°C = {fahrenheit:.2f}°F")

    elif choice == "3":
        kilograms = float(input("Enter Kilograms: "))
        pounds = kilograms_to_pounds(kilograms)

        print(f"{kilograms} kg = {pounds:.2f} pounds")

    elif choice == "4":
        print("Goodbye!")
        break

    else: 
        print("Invalid option.")