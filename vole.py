import argparse
from memory import program_yukle
from cpu import calistir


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


def son_durum_yazdir(durum, yazmaclar, kutular, ilk_kutular):
    print("FINAL STATE:")
    print(durum)

    print("Registers:")

    for i in range(0, 16, 4):
        satir = []
        for j in range(i, i + 4):
            satir.append(f"R{j:X}={yazmaclar[j]:02X}")

        print("  " + "  ".join(satir))

    print("Changed memory:")

    #Belleğin ilk ve son halini karşılaştırıyoruz
    for adres in range(256):
        if kutular[adres] != ilk_kutular[adres]:
            print(f"  [{adres:02X}]={kutular[adres]:02X}")


def ana():
    parametreler = parametreleri_al()

    if not baslangic_kontrol(parametreler.baslangic):
        print("Invalid start address")
        return 1

    baslangic = int(parametreler.baslangic, 16)

    kutular, hatalar = program_yukle(parametreler.program)

    if hatalar:
        for hata in hatalar:
            print(hata)
        return 1

    ilk_kutular = kutular.copy() #program çalışmadan önceki belleği saklıyoruz

    cikti, iz, durum, yazmaclar = calistir(
        kutular, baslangic, parametreler.iz_ac
    )

    print("OUTPUT:")

    for satir in cikti:
        print(satir)

    if parametreler.iz_ac:
        print("TRACE:")
        print("  STEP PC IR    INSTRUCTION            EFFECT")

        for satir in iz:
            print(satir)

    son_durum_yazdir(durum, yazmaclar, kutular, ilk_kutular)

    return 0


if __name__ == "__main__":
    raise SystemExit(ana())