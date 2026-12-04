# Suplimentar: afiseaza toate numerele impare pana la n.
# Exemplu: n = 10  ->  1, 3, 5, 7, 9


class NumereImpare:
    def citeste_n(self):
        """Intreaba pana primeste un numar intreg valid."""
        while True:
            text = input("Introdu n: ").strip()

            if text == "":
                print("Nu ai scris nimic. Te rog introdu un numar intreg (ex: 10).\n")
                continue

            try:
                return int(text)
            except ValueError:
                print(f'"{text}" nu este un numar intreg. Incearca din nou.\n')

    def o_runda(self):
        n = self.citeste_n()

        if n < 1:
            print(f"Nu exista numere impare pozitive pana la {n}.")
            return

        # range(1, n + 1, 2): pornim de la 1, sarim din 2 in 2, includem si n
        impare = range(1, n + 1, 2)
        print(", ".join(str(i) for i in impare))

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
        print("=== Numere impare pana la n ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            print("\nProgram oprit.")
        print("La revedere!")


NumereImpare().porneste()
