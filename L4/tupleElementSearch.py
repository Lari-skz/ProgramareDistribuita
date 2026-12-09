# TupleElementSearch.py
# Creeaza o tupla din numere citite de la tastatura,
# apoi cauta o valoare in ea si afiseaza indexul.


class TupleElementSearch:

    # Cere numere separate prin virgula pana cand toate sunt intregi valide.
    # Returneaza o TUPLA, nu o lista.
    def read_tuple(self):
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
                # Construim lista pas cu pas (o tupla nu se poate modifica),
                # apoi o transformam in tupla la final.
                return tuple(numbers)

    # Cere un singur numar intreg pana cand userul scrie unul valid
    def read_value(self):
        while True:
            text = input("Ce valoare cauti? ").strip()
            try:
                return int(text)
            except ValueError:
                print("Trebuie sa introduci un numar intreg. Incearca din nou.")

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
            numbers = self.read_tuple()
            print(f"Tupla: {numbers}")

            value = self.read_value()

            # "in" verifica daca valoarea exista in tupla
            if value in numbers:
                # .index() da pozitia primei aparitii; numaratoarea incepe de la 0
                position = numbers.index(value)
                print(f"{value} se regaseste in tupla la indexul {position}.")
            else:
                print(f"{value} NU se regaseste in tupla.")

            if not self.wants_to_continue():
                print("La revedere!")
                break


# Cream obiectul si pornim programul
program = TupleElementSearch()
program.run()