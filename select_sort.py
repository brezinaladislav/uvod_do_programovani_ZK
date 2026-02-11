import time

class serazovac:
    def __init__(self, seznam_cisel):
        self.cisla = seznam_cisel
    def serazeni_cisel(self, smer_razeni):
        pocet_cisel = len(self.cisla)
        zacatek = time.perf_counter()
        for i in range(pocet_cisel):
            pozice_nej = i
            for j in range(i + 1, pocet_cisel):
                # seřazení vzestupně
                if smer_razeni == 1:
                    if self.cisla[j] < self.cisla[pozice_nej]:
                        pozice_nej = j
                # seřazení sestupně
                else:
                    if self.cisla[j] > self.cisla[pozice_nej]:
                        pozice_nej = j
            schovane_cislo = self.cisla[i]
            self.cisla[i] = self.cisla[pozice_nej]
            self.cisla[pozice_nej] = schovane_cislo
        konec = time.perf_counter()
        self.cas_trizeni = (konec-zacatek)*1000

print("NEUSPOŘÁDANÁ POSLOUPNOST")
while True:
    try:
        posloupnost = input("Zadejte neuspořádanou posloupnost reálných čísel (jako oddělovač použijte mezeru): ")
        seznam_cisel = [float(x) for x in posloupnost.split()]
        break
    except ValueError:
        print("Zadejte pouze čísla.")

print("SMĚR SEŘAZENÍ")
print("Pro seřazení čísel vzestupně zadejte 1.")
print("Pro seřazení čísel sestupně zadejte 2.")

while True:
    try:
        smer_razeni = int(input("Zadejte požadovanou možnost: "))
        if smer_razeni in (1, 2):
            break
        else:
            print("Zadejte číslo 1 nebo 2.")
    except ValueError:
        print("Zadejte číslo 1 nebo 2.")

serazeni = serazovac(seznam_cisel)
serazeni.serazeni_cisel(smer_razeni)
print("SEŘAZENÁ POSLOUPNOST")
print(f"{serazeni.cisla}")
print("ČAS VÝPOČTU")
print(f"Seřazení čísel proběhlo za: {serazeni.cas_trizeni:.2f} milisekund (1 s = 1 000 ms).")