
def przywitaj(imie):
    return f"Cześć, {imie}!"


def main():
    imiona = ["Ala", "Bartek"]
    for imie in imiona:
        print(przywitaj(imie))


if __name__ == "__main__":
    main()