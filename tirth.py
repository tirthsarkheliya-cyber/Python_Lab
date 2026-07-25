#welcome
print("\nwelcome to the interactive personal data collector!\n")

 #collecting info!
Name = str(input("Please Enter Your Name : "))
Age = int(input("Please Enter Your Age : "))
Height = float(input("Please enter your Height in meters :"))
Fav_Number = int(input("Please enter your favourite number :"))

print("\n Thank you! Here is the information we collected:\n")

#Displaying the collected data along with their types and memory addresses

print(f"Name: {Name} (Type: {type(Name)}, memory Address: {id(Name)})")
print(f"Age: {Age} (Type: {type(Age)}, memory Address: {id(Age)})")
print(f"Height: {Height} (Type: {type(Height)}, memory Address: {id(Height)})")
print(f"Fav_Number: {Fav_Number} (Type: {type(Fav_Number)}, memory Address: {id(Fav_Number)})")

#Calculating the approximate birth year (Based on the 2026 anchor year in the example)

birth_year = 2026 - Age
print(f"Your birth year is approximately: {birth_year} (based on your age of {Age})\n")

print("Thank you for using the Personal Data Collector. Goodbye!")