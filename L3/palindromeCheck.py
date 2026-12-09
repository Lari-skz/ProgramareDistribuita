# PalindromeChecker.py
# Verifica daca un cuvant este palindrom (ex: "ana", "cojoc").


class PalindromeChecker:

    # Returneaza True daca cuvantul e palindrom, altfel False
    def is_palindrome(self, word):
        word = word.lower()  # "Ana" devine "ana"

        # Construim cuvantul invers: "cal" -> "c" -> "ac" -> "lac"
        reversed_word = ""
        for letter in word:
            reversed_word = letter + reversed_word

        return word == reversed_word

    # Cere un cuvant pana cand userul scrie doar litere
    def read_word(self):
        while True:
            word = input("Introdu un cuvant: ").strip()
            if word.isalpha():
                return word
            print("Cuvantul trebuie sa contina doar litere. Incearca din nou.")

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
            word = self.read_word()

            if self.is_palindrome(word):
                print(f'"{word}" ESTE palindrom.')
            else:
                print(f'"{word}" NU ESTE palindrom.')

            if not self.wants_to_continue():
                print("La revedere!")
                break


# Cream obiectul si pornim programul
checker = PalindromeChecker()
checker.run()