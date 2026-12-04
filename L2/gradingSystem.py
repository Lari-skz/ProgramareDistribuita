# GradingSystem
# Cere un scor intre 0 si 100 si afiseaza nota (A, B, C, D sau F).


class SistemNotare:
    def citeste_scor(self):
        """Intreaba pana primeste un scor valid intre 0 si 100."""
        while True:
            text = input("Introdu scorul (0-100): ").strip()

            # 1. Doar Enter
            if text == "":
                print("Nu ai scris nimic. Te rog introdu un scor (ex: 85).\n")
                continue

            # 2. Acceptam si virgula (ex: 89,5)
            text = text.replace(",", ".")

            # 3. Transformam textul in numar
            try:
                scor = float(text)
            except ValueError:
                print(f'"{text}" nu este un numar valid. Incearca din nou.\n')
                continue

            # 4. Scorul trebuie sa fie intre 0 si 100
            #    (asta elimina si nan si inf, pentru ca ele nu trec de verificare)
            if not (0 <= scor <= 100):
                print("Scorul trebuie sa fie intre 0 si 100.\n")
                continue

            return scor

    def calculeaza_nota(self, scor):
        # Verificam de sus in jos. Primul "if" adevarat castiga.
        if scor >= 90:
            return "A"
        elif scor >= 80:
            return "B"
        elif scor >= 70:
            return "C"
        elif scor >= 60:
            return "D"
        else:
            return "F"

    def o_runda(self):
        scor = self.citeste_scor()
        print(f"Scor {scor:g} -> Nota {self.calculeaza_nota(scor)}")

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
        print("=== Sistem de notare ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            print("\nProgram oprit.")
        print("La revedere!")


SistemNotare().porneste()
