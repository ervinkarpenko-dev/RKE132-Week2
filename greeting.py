#"Tervitus"


perekonnanimi = input("Sisesta oma perekonnanimi: ")
sugu = input("Sisesta oma sugu (m/n): ").lower()

if sugu == "m":
    print("Tere, härra", perekonnanimi + "!")

elif sugu == "n":
    print("Tere, proua", perekonnanimi + "!")

else:
    print("Tere tulemast,", perekonnanimi,
          " (sugu ei olegi tähtis).")