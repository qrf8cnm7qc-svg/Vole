import argparse
import os


def parametreleri_al():
    ayristirici = argparse.ArgumentParser(
        description="Vole Makinesi Simulatoru"
    )

    ayristirici.add_argument("program")
    ayristirici.add_argument("--trace", dest="iz_ac", action="store_true")
    ayristirici.add_argument("--start", dest="baslangic", default="00")

    return ayristirici.parse_args()


def baslangic_kontrol(adres):
    if len(adres) != 2:
        return False

    for karakter in adres:
        if karakter not in "0123456789ABCDEFabcdef":
            return False

    return True


def dosya_kontrol(dosya):
    return os.path.isfile(dosya)


def ana():
    parametreler = parametreleri_al()

    if not baslangic_kontrol(parametreler.baslangic):
        print("Invalid start address")
        return

    if not dosya_kontrol(parametreler.program):
        print("Program file not found")
        return

    baslangic = int(parametreler.baslangic, 16)
    iz_ac = parametreler.iz_ac
    program = parametreler.program

    return program, baslangic, iz_ac


if __name__ == "__main__":
    ana()