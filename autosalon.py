# KLASA VOZILO (osnovna klasa)
# Ovo je "obično" vozilo.
class Vozilo:
    # Konstruktor – samo spremamo podatke koje korisnik unese
    def __init__(self, marka, model, godina_proizvodnje, cijena):
        self.marka = marka
        self.model = model
        self.godina_proizvodnje = godina_proizvodnje
        self.cijena = cijena

    # Ispis svih podataka o vozilu
    def info(self):
        print(f"Marka: {self.marka}, Model: {self.model}, Godina: {self.godina_proizvodnje}, Cijena: {self.cijena} EUR")

    # Promjena cijene vozila
    def promijeni_cijenu(self, nova_cijena):
        self.cijena = nova_cijena
        print(f"Cijena promijenjena na {self.cijena} EUR")


# KLASA ELEKTRIČNO VOZILO (nasljeđuje Vozilo)
# Isto kao obično vozilo, samo ima još i domet baterije.
class ElektricnoVozilo(Vozilo):
    def __init__(self, marka, model, godina_proizvodnje, cijena, domet_baterije):
        super().__init__(marka, model, godina_proizvodnje, cijena)  # Postavi osnovne podatke
        self.domet_baterije = domet_baterije

    # Ispis podataka + dodatni ispis za bateriju
    def info(self):
        super().info()
        print(f"Domet baterije: {self.domet_baterije} km")


# Ispis izbornika (što korisnik može odabrati)
def ispisi_izbornik():
    print("--- AUTOSALON v2.0 ---")
    print("1. Dodaj obično vozilo")
    print("2. Dodaj električno vozilo")
    print("3. Pronađi vozilo")
    print("4. Promijeni cijenu vozilu")
    print("5. Ispiši sva vozila")
    print("0. Izlaz")
    print("----------------------")


# Funkcija za unos običnog vozila
def unosVozila():
    marka = input("Unesi marku: ")
    model = input("Unesi model: ")
    godina = int(input("Unesi godinu proizvodnje: "))
    cijena = float(input("Unesi cijenu: "))
    return Vozilo(marka, model, godina, cijena)


# Funkcija za unos električnog vozila
def unosElVozila():
    marka = input("Unesi marku: ")
    model = input("Unesi model: ")
    godina = int(input("Unesi godinu proizvodnje: "))
    cijena = float(input("Unesi cijenu: "))
    domet = int(input("Unesi domet baterije (km): "))
    return ElektricnoVozilo(marka, model, godina, cijena, domet)


# Pronalazak vozila po marki i modelu
def pronadji_vozilo(lista_vozila):
    marka = input("Unesi marku za pretragu: ")
    model = input("Unesi model za pretragu: ")

    for v in lista_vozila:
        # Ako se marka i model poklapaju → vraćamo vozilo
        if v.marka.lower() == marka.lower() and v.model.lower() == model.lower():
            return v

    print("Vozilo nije pronađeno.")
    return None


# Ovdje spremamo sva vozila
autosalon = []

# Glavna petlja – program radi dok korisnik ne odabere izlaz
while True:
    ispisi_izbornik()  # Pokaži izbornik

    try:
        izbor = int(input("Odaberi opciju: "))
    except ValueError:
        print("Mora biti broj!")
        continue

    # Obrada odabira

    if izbor == 1:
        print("Odabrali ste: Dodaj obično vozilo")
        vozilo = unosVozila()
        autosalon.append(vozilo)
        print("Dodano!")

    elif izbor == 2:
        print("Odabrali ste: Dodaj električno vozilo")
        elvozilo = unosElVozila()
        autosalon.append(elvozilo)
        print("Dodano!")

    elif izbor == 3:
        print("Odabrali ste: Pronađi vozilo")
        v = pronadji_vozilo(autosalon)
        if v:
            v.info()

    elif izbor == 4:
        print("Odabrali ste: Promijeni cijenu")
        v = pronadji_vozilo(autosalon)
        if v:
            try:
                nova = float(input("Nova cijena: "))
                v.promijeni_cijenu(nova)
            except ValueError:
                print("Krivi unos!")

    elif izbor == 5:
        print("Odabrali ste: Ispiši sva vozila")
        if not autosalon:
            print("Nema vozila u bazi.")
        for v in autosalon:
            v.info()
            print("---")

    elif izbor == 0:
        print("Izlaz iz programa...")
        break

    else:
        print("Nepostojeća opcija!")("Neispravan izbor! Pokušaj ponovno.")



