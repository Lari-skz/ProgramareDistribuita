# MultiplesFinder
# Cere doua numere x si y si afiseaza toti multiplii lui x mai mici decat y.
# Exemplu: x = 3, y = 20  ->  3, 6, 9, 12, 15, 18


class GasitorMultipli:
    def citeste_intreg(self, mesaj):
        """Intreaba pana primeste un numar intreg valid."""
        while True:
            text = input(mesaj).strip()

            if text == "":
                print("Nu ai scris nimic. Te rog introdu un numar intreg.\n")
                continue

            try:
                return int(text)
            except ValueError:
                print(f'"{text}" nu este un numar intreg. Incearca din nou.\n')

    def citeste_x(self):
        """x trebuie sa fie pozitiv. Cu x = 0, singurul multiplu ar fi 0."""
        while True:
            x = self.citeste_intreg("Introdu x (numar intreg pozitiv): ")
            if x > 0:
                return x
            print("x trebuie sa fie mai mare decat 0.\n")

    def o_runda(self):
        x = self.citeste_x()
        y = self.citeste_intreg("Introdu y (limita): ")

        # range(start, stop, pas): pornim de la x, mergem din x in x, ne oprim INAINTE de y
        multipli = list(range(x, y, x))

        if len(multipli) == 0:
            print(f"Nu exista multipli ai lui {x} mai mici decat {y}.")
        else:
            # ", ".join(...) lipeste elementele cu virgula intre ele
            print(f"Multiplii lui {x} mai mici decat {y}:")
            print(", ".join(str(m) for m in multipli))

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
        print("=== Gasitor de multipli ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            print("\nProgram oprit.")
        print("La revedere!")


GasitorMultipli().porneste()
