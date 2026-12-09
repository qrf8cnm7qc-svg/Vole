import argparse


def parametreleri_al():
    ayristirici = argparse.ArgumentParser(
        description="Vole Makinesi Simulatoru"
    )

    ayristirici.add_argument("program")
    ayristirici.add_argument("--trace", action="store_true")
    ayristirici.add_argument("--start", default="00")

    return ayristirici.parse_args()


def baslangic_kontrol(adres):
    if len(adres) != 2:
        return False

    for karakter in adres:
        if karakter not in "0123456789ABCDEFabcdef":
            return False

    return True


def ana():
    parametreler = parametreleri_al()

    if not baslangic_kontrol(parametreler.start):
        print("Invalid start address")
        return


if __name__ == "__main__":
    ana()