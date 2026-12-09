# DistanceBetweenPoints.py
# Calculeaza distanta dintre doua puncte:
# distanta = radical din ((x2 - x1)^2 + (y2 - y1)^2)

import math  # pentru math.sqrt() = radical


class DistanceCalculator:

    def distance(self, x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        return math.sqrt(dx ** 2 + dy ** 2)  # ** inseamna putere

    # Cere un numar pana cand userul scrie unul valid (accepta si 7,6)
    def read_number(self, message):
        while True:
            text = input(message).strip().replace(",", ".")  # "7,6" -> "7.6"
            # Daca float() nu poate converti textul, sarim la "except"
            try:
                return float(text)
            except ValueError:
                print("Trebuie sa introduci un numar (ex: 7.6 sau 7,6). Incearca din nou.")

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
            print("Primul punct:")
            x1 = self.read_number("  x1 = ")
            y1 = self.read_number("  y1 = ")

            print("Al doilea punct:")
            x2 = self.read_number("  x2 = ")
            y2 = self.read_number("  y2 = ")

            result = self.distance(x1, y1, x2, y2)
            print(f"Distanta dintre ({x1}, {y1}) si ({x2}, {y2}) este {result:.2f}")

            if not self.wants_to_continue():
                print("La revedere!")
                break


# Cream obiectul si pornim programul
calculator = DistanceCalculator()
calculator.run()