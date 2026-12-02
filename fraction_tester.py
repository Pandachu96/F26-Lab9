from fraction import Fraction


def main():
    f1 = Fraction(7, 9)
    f2 = Fraction(3, 4)
    print(f1 + f2)  # Addition test
    print(f1 - f2)  # Subtraction test
    print(f1 == f2)  # -eq test
    print(f1 != f2)  # -ne test
    print(f1 > f2)  # -gt test
    print(f1 <= f2)   # -le test

if __name__ == '__main__':
    main()