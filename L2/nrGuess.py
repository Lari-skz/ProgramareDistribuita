# NumberGuessing
# Programul alege un numar aleator intre 1 si 20.
# Utilizatorul are 5 incercari sa il ghiceasca.

import random  # modul care ne da numere aleatoare


class GhicesteNumarul:
    MINIM = 1
    MAXIM = 20
    INCERCARI = 5

    def citeste_ghicire(self):
        """Intreaba pana primeste un numar intreg intre 1 si 20.
        Greselile de scriere NU consuma incercari."""
        while True:
            text = input(f"Ghiceste un numar ({self.MINIM}-{self.MAXIM}): ").strip()

            if text == "":
                print("Nu ai scris nimic. Incearca din nou.\n")
                continue

            try:
                numar = int(text)
            except ValueError:
                print(f'"{text}" nu este un numar intreg. Incearca din nou.\n')
                continue

            if not (self.MINIM <= numar <= self.MAXIM):
                print(f"Numarul trebuie sa fie intre {self.MINIM} si {self.MAXIM}.\n")
                continue

            return numar

    def o_runda(self):
        """Un joc complet: un numar secret nou si 5 incercari."""
        print(f"M-am gandit la un numar intre {self.MINIM} si {self.MAXIM}. "
              f"Ai {self.INCERCARI} incercari.\n")

        secret = random.randint(self.MINIM, self.MAXIM)  # include si 1, si 20

        try:
            for incercare in range(1, self.INCERCARI + 1):
                print(f"Incercarea {incercare} din {self.INCERCARI}")
                ghicire = self.citeste_ghicire()

                if ghicire > secret:
                    print("Prea mare!\n")
                elif ghicire < secret:
                    print("Prea mic!\n")
                else:
                    print(f"Corect! Ai ghicit din {incercare} incercari.")
                    return  # a castigat, jocul s-a terminat

            # Daca am ajuns aici, s-au terminat incercarile
            print(f"Ai pierdut. Numarul era {secret}.")
        except (KeyboardInterrupt, EOFError):
            print(f"\nJoc oprit. Numarul era {secret}.")
            raise  # lasam porneste() sa opreasca programul

    def vrea_sa_continue(self):
        """Intreaba ca la comenzile Linux: [Y/n]. Enter = da (Y e implicit)."""
        while True:
            raspuns = input("\nDoresti sa continui? [Y/n] ").strip().lower()
            if raspuns in ("", "y", "yes"):
                print()
                return True
            if raspuns in ("n", "no"):
                return False
            print("Te rog raspunde cu y sau n.")

    def porneste(self):
        print("=== Ghiceste numarul ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            print("Program oprit.")
        print("La revedere!")


GhicesteNumarul().porneste()
