# OddOrEven
# Cere un numar intreg si spune daca este par sau impar.
# Hint: % da restul impartirii. Daca numar % 2 == 0, numarul e par.


class ParSauImpar:
    def citeste_intreg(self):
        """Intreaba utilizatorul pana cand primeste un numar intreg valid."""
        while True:
            text = input("Introdu un numar intreg: ").strip()

            # 1. Doar Enter
            if text == "":
                print("Nu ai scris nimic. Te rog introdu un numar intreg (ex: 7).\n")
                continue

            # 2. Incercam sa il transformam in intreg
            try:
                return int(text)
            except ValueError:
                pass  # nu e intreg, verificam mai jos de ce

            # 3. Poate e un numar cu zecimale (ex: 4.5 sau 4,5)
            try:
                float(text.replace(",", "."))
                print(f'"{text}" are zecimale. Doar numerele intregi pot fi pare sau impare.\n')
            except ValueError:
                print(f'"{text}" nu este un numar. Incearca din nou.\n')

    def o_runda(self):
        numar = self.citeste_intreg()

        if numar % 2 == 0:
            print(f"{numar} este PAR.")
        else:
            print(f"{numar} este IMPAR.")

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
        print("=== Par sau impar ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            print("\nProgram oprit.")
        print("La revedere!")


ParSauImpar().porneste()