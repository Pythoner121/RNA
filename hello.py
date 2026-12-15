
def przywitaj(imie):
    return f"Cześć, {imie}!"


def main():
    imiona = ["Ala", "Bartek"]
    print("Something in main")
    for imie in imiona:
        print(przywitaj(imie))


if __name__ == "__main__":
    main()