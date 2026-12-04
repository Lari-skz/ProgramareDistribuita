# InterestCalculator
# Calculeaza dobanda simpla.
# Formula: Interest = (Principal * Rate * Time) / 100


class CalculatorDobanda:
    def citeste_numar(self, mesaj, permite_zero=True):
        """Intreaba pana primeste un numar valid, care nu e negativ."""
        while True:
            text = input(mesaj).strip()

            # 1. Doar Enter
            if text == "":
                print("Nu ai scris nimic. Te rog introdu un numar.\n")
                continue

            # 2. Acceptam si virgula (ex: 2,5)
            text = text.replace(",", ".")

            # 3. Transformam textul in numar
            try:
                numar = float(text)
            except ValueError:
                print(f'"{text}" nu este un numar valid. Incearca din nou.\n')
                continue

            # 4. nan si inf nu sunt numere "normale"
            if numar != numar or numar in (float("inf"), float("-inf")):
                print("Te rog introdu un numar normal, nu nan sau infinit.\n")
                continue

            # 5. Nu are sens sa fie negativ
            if numar < 0:
                print("Numarul nu poate fi negativ.\n")
                continue

            # 6. Unele valori nu pot fi 0 (ex: suma imprumutata)
            if numar == 0 and not permite_zero:
                print("Numarul trebuie sa fie mai mare decat 0.\n")
                continue

            return numar

    def calculeaza_dobanda(self, principal, rata, timp):
        return (principal * rata * timp) / 100

    def o_runda(self):
        principal = self.citeste_numar("Suma initiala (principalul): ", permite_zero=False)
        rata = self.citeste_numar("Rata anuala a dobanzii in % (ex: 5): ")
        timp = self.citeste_numar("Timpul in ani: ")

        dobanda = self.calculeaza_dobanda(principal, rata, timp)
        total = principal + dobanda

        print(f"\nDobanda: {dobanda:.2f}")
        print(f"Suma totala (principal + dobanda): {total:.2f}")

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
        print("=== Calculator de dobanda ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            print("\nProgram oprit.")
        print("La revedere!")


CalculatorDobanda().porneste()
