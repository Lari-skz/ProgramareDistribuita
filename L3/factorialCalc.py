# FactorialCalculator.py
# Calculeaza factorialul unui numar: n! = 1 * 2 * ... * n, iar 0! = 1


class FactorialCalculator:

    # Inmultim pe rand 1, 2, ..., n (pornim de la 1, asa si 0! iese 1)
    def factorial(self, n):
        result = 1
        for number in range(1, n + 1):
            result = result * number
        return result

    # Cere un numar intreg >= 0 pana cand userul scrie unul valid
    def read_number(self):
        while True:
            text = input("Introdu un numar intreg (>= 0): ").strip()
            # .isdigit() accepta doar cifre, deci respinge si "abc" si "-3"
            if text.isdigit():
                return int(text)
            print("Trebuie sa introduci un numar intreg pozitiv sau 0. Incearca din nou.")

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
            n = self.read_number()
            print(f"{n}! = {self.factorial(n)}")

            if not self.wants_to_continue():
                print("La revedere!")
                break


# Cream obiectul si pornim programul
calculator = FactorialCalculator()
calculator.run()