import random
#seznam z vprašanji---vprašanje=odgovor;alternativni odgovori_<---presledek mora biti zraven------------------------------------------------------------------------------------------------------------------
vprasanja=[]
print(len(vprasanja))
#sistem za spraševanje----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def sprasevanje():
    random.shuffle(vprasanja)
    print("Prevedi sledeče besede.")
    for i in vprasanja:
        x=i.find("=")
        z=i.find(";")
        y=input(i[:x]+" ")
        if y in i[x+1:]:
            print(i[x+1].upper()+i[x+2:z]+". Pravilno.")
        else:
            print(i[x+1].upper()+i[x+2:z]+". Nepravilno.")
    meni()
#koda za izpis menija-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def meni():
    print("Če želite ponoviti igro, vpišite *ponovitev*, če želite izpis rešitev, vpišite *izpis*, če želite zaključiti z igro izpišite *konec*")
    x=input("   ")
    if x=="ponovitev":
        sprasevanje()
    elif x=="konec":
        quit()
    elif x=="izpis":
        izpis()
        meni()
    else:
        print("Nejasen ukaz. Preusmerjam nazaj na meni.")
        meni()

def izpis():
    izpis=sorted(vprasanja)
    for l in izpis:
        g=l.find(";")
        print(l[:g])
#začetek delovanja programa-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
sprasevanje()
