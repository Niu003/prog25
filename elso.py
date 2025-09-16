import random


szamok = []

#100 elemű lista feltöltése 1-99 közötti véletlenszámokkal
for i in range(100): 
    #.... szám generálás
    rszam = random.randint(1, 100)

    # szám elhelyezése a listában
    szamok.append(rszam)

#Ellenőrzés
print(szamok)


# egyszámjáték
jatek_szam = 0
nem_talaltdb = 0

# kitalálandó szám beállítása
kitalalando_szam = random.randint(1, 100)





