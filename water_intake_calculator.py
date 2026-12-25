#"Veejoomise kalkulaator"

klaas = 250
paevanorm = 2000

klaasid = int(input("Mitu klaasi vett oled täna joonud? "))

vesi = klaasid * klaas

protsent = vesi / paevanorm * 100

print("Päevase normi täitmine:", protsent, "%")

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")

elif protsent < 100:
    print("Tubli, jätka samas vaimus!")

else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")