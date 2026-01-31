#Alusta programmi
#Kysib kasutajalt, mis paev on homme
#salvesta vastus muutujasse day
#kui day on vordne sonaga toopaev, valjasta ekraanile: ma lahen magama...
#muidu, kui day on vordne sonaga puhkepaev, valjasta ekraanile: veel yks osa netflixist
#muidu, kui sisestus ei olnud oige, siis valjasta ekraanile: vale vaartus
#lopeta programm

""" day = input("Mis paev on homme? (toopaev/puhkepaev):")
if day == "toopaev":
    print("Ma lahen magama, head ood!")
elif day == "puhkepaev":
    print("Veel yks osa Netflixist")
else:
    print("Vale vaartus") """



#Finantsnoustaja

""" print("Tere tulemast programmi 'Finantsn]ustaja'!")
print ("Sinu isiklik noustaja ei tee emotsionaalseid oste.")

money = int(input("Kui palju raha sul praegu on?"))

if money < 2500:
    print("Pole piisavalt raha. Kogu edasi!")
elif money == 2500:
    print("Palju onne, saad osta uue iPhone sularahaga!")
else:
    print("Saad ostu teha ja raha jaab veel yle.") """


#Sammulugeja
#

goal = 10000
steps = int(input("Mitu sammu oled juba teinud?"))

percent = (steps/goal) * 100

print(f"{percent}%")
if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli, oled peaaegu kohal!")
elif percent < 100:
    print("Suureparane, oled peaaegu kohal!")
else:
    print("Palju onne, oled oma eesmargi taitnud!") 