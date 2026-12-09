# MaximumMinimum.py
# Citeste o lista de numere intregi separate prin virgula
# si afiseaza maximul si minimul.


class MaximumMinimum:

    # Cere numere separate prin virgula pana cand toate sunt intregi valide.
    # Exemplu: "3, 7, -2" -> [3, 7, -2]
    def read_numbers(self):
        while True:
            text = input("Introdu numere intregi separate prin virgula: ")
            parts = text.split(",")  # "3, 7, -2" -> ["3", " 7", " -2"]

            numbers = []
            all_valid = True

            for part in parts:
                part = part.strip()  # " 7" -> "7"
                try:
                    numbers.append(int(part))
                except ValueError:
                    # Un singur element gresit (ex: "abc" sau gol) strica toata lista
                    print(f'"{part}" nu este un numar intreg. Incearca din nou.')
                    all_valid = False
                    break  # nu mai are rost sa verificam restul

            if all_valid:
                return numbers

    # Returneaza True pentru "y" si False pentru "n"
    def wants_to_continue(self):
        while True:
            answer = input("Doresti sa continui? (y/n): ").strip().lower()
            if answer == "y":
                return True
            if answer == "n":
                return False
            print("Raspunde doar cu y sau n.")

    # Programul principal: se repeta pana cand userul alege "n"
    def run(self):
        while True:
            numbers = self.read_numbers()
            print(f"Lista: {numbers}")

            # max() si min() sunt functii gata facute din Python
            print(f"Maximul este: {max(numbers)}")
            print(f"Minimul este: {min(numbers)}")

            if not self.wants_to_continue():
                print("La revedere!")
                break


# Cream obiectul si pornim programul
program = MaximumMinimum()
program.run()