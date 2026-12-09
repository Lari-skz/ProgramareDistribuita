# RemoveDuplicates.py
# Citeste o lista de numere separate prin virgula, elimina duplicatele
# si afiseaza valorile unice in ordinea in care au aparut prima data.
# Exemplu: 1, 1, 2, 3, 4, 4, 5, 4 -> 1, 2, 3, 4, 5


class RemoveDuplicates:

    # Cere numere separate prin virgula pana cand toate sunt intregi valide
    def read_numbers(self):
        while True:
            text = input("Introdu numere intregi separate prin virgula: ")
            parts = text.split(",")

            numbers = []
            all_valid = True

            for part in parts:
                part = part.strip()
                try:
                    numbers.append(int(part))
                except ValueError:
                    print(f'"{part}" nu este un numar intreg. Incearca din nou.')
                    all_valid = False
                    break

            if all_valid:
                return numbers

    # Pastreaza doar prima aparitie a fiecarui numar
    def remove_duplicates(self, numbers):
        unique_numbers = []
        for number in numbers:
            # Adaugam numarul doar daca nu l-am vazut deja
            if number not in unique_numbers:
                unique_numbers.append(number)
        return unique_numbers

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
            unique_numbers = self.remove_duplicates(numbers)

            # Construim textul "1, 2, 3": fiecare numar devine text,
            # apoi le lipim intre ele cu ", "
            text_numbers = []
            for number in unique_numbers:
                text_numbers.append(str(number))
            print("Output: " + ", ".join(text_numbers))

            if not self.wants_to_continue():
                print("La revedere!")
                break


# Cream obiectul si pornim programul
program = RemoveDuplicates()
program.run()