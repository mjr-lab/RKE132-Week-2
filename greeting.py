#Tervitus

name = input("Sisesta oma perekonnanimi!")
gender = input("Sisesta oma sugu (kas m või n)")

if gender == "m":
    print(f"Tere, härra {name}!")
elif gender == "n":
    print(f"Tere, proua {name}!")
else:
    print(f"Tere tulemast, {name}! (sugu ei olegi tähtis).")

