# Ex1 - TemperatureConversion
# Cere o temperatura in grade Celsius si o transforma in grade Fahrenheit.
# Formula: Fahrenheit = Celsius * 9/5 + 32


class ConvertorTemperatura:
    ZERO_ABSOLUT = -273.15  # cea mai mica temperatura posibila in Celsius

    def citeste_celsius(self):
        """Intreaba utilizatorul pana cand primeste un numar valid."""
        while True:
            text = input("Introdu temperatura in grade Celsius: ")

            # Scoatem spatiile de la inceput si de la final
            text = text.strip()

            # Cazul in care utilizatorul apasa doar Enter
            if text == "":
                print("Nu ai scris nimic. Te rog introdu un numar (ex: 25 sau 36.6).\n")
                continue

            # Acceptam si virgula ca separator zecimal (ex: 36,6)
            text = text.replace(",", ".")

            # Incercam sa transformam textul in numar
            try:
                celsius = float(text)
            except ValueError:
                print(f'"{text}" nu este un numar valid. Incearca din nou.\n')
                continue

            # float() accepta si "nan" sau "inf" - nu sunt temperaturi reale
            if celsius != celsius or celsius in (float("inf"), float("-inf")):
                print("Te rog introdu un numar normal, nu nan sau infinit.\n")
                continue

            # Nu exista temperaturi sub zero absolut
            if celsius < self.ZERO_ABSOLUT:
                print(f"Temperatura nu poate fi sub zero absolut ({self.ZERO_ABSOLUT} °C).\n")
                continue

            return celsius

    def celsius_in_fahrenheit(self, celsius):
        return celsius * 9 / 5 + 32

    def o_runda(self):
        celsius = self.citeste_celsius()
        fahrenheit = self.celsius_in_fahrenheit(celsius)
        print(f"{celsius:.2f} °C = {fahrenheit:.2f} °F")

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
        print("=== Convertor Celsius -> Fahrenheit ===")
        try:
            while True:
                self.o_runda()
                if not self.vrea_sa_continue():
                    break
        except (KeyboardInterrupt, EOFError):
            # Ctrl+C sau Ctrl+D: iesim frumos, fara mesaj de eroare urat
            print("\nProgram oprit.")
        print("La revedere!")


ConvertorTemperatura().porneste()
