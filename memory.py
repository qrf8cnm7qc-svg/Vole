class Bellek:
    def __init__(self):
        self.boyut = 256
        self.kutular = [0] * self.boyut #256 bellek hücresinin başlangıç değeri 0

    def adres_kontrol(self, adres):
        return isinstance(adres, int) and 0 <= adres < self.boyut

    def deger_kontrol(self, deger):
        return isinstance(deger, int) and 0 <= deger <= 255

    def oku(self, adres):
        if not self.adres_kontrol(adres):
            raise ValueError("Gecersiz bellek adresi")
        return self.kutular[adres]

    def yaz(self, adres, deger):
        if not self.adres_kontrol(adres):
            raise ValueError("Gecersiz bellek adresi")
        if not self.deger_kontrol(deger):
            raise ValueError("Gecersiz bellek degeri")
        self.kutular[adres] = deger

    def sifirla(self):
        for i in range(self.boyut):
            self.kutular[i] = 0


def yukle(kutular, adres): #1 ve D işlem kodları
    return kutular[adres]


def kaydet(kutular, adres, deger): #3 ve E işlem kodları
    kutular[adres] = deger


def sabit_yukle(xy):
    return xy


def cikti_hazirla(deger, t):
    if t == 0:
        return f"{deger:02X}"
    elif t == 1:
        if deger >= 128:
            return deger - 256 #işaretli onluk karşılığını buluyoruz
        return deger
    elif t == 2:
        return chr(deger)
    elif t == 3:
        from float8 import coz
        return coz(deger)
    return None


def hex_kontrol(metin):
    return all(karakter in "0123456789ABCDEFabcdef" for karakter in metin)


def program_yukle(dosya_adi):
    bellek = Bellek()
    hatalar = []

    try:
        with open(dosya_adi, "r", encoding="utf-8-sig") as dosya:
            satirlar = dosya.readlines()
    except (OSError, UnicodeError):
        hatalar.append("Cannot read program file")
        return bellek.kutular, hatalar

    for satir_no, satir in enumerate(satirlar, 1):
        satir = satir.split(";", 1)[0].strip() #açıklama kısımlarını almıyoruz

        if not satir:
            continue

        if ":" not in satir:
            hatalar.append(f"Line {satir_no}: missing ':' in '{satir}'")
            continue

        parcalar = satir.split(":")

        if len(parcalar) != 2:
            hatalar.append(f"Line {satir_no}: invalid format '{satir}'")
            continue

        adres = parcalar[0].strip()
        deger = parcalar[1].strip()

        if len(adres) != 2 or not hex_kontrol(adres):
            hatalar.append(f"Line {satir_no}: invalid hex address '{satir}'")
            continue

        if len(deger) not in (2, 4) or not hex_kontrol(deger):
            hatalar.append(f"Line {satir_no}: invalid hex value '{satir}'")
            continue

        adres = int(adres, 16)
        sayi = int(deger, 16)

        if len(deger) == 4:
            if adres == 255:
                hatalar.append(f"Line {satir_no}: instruction exceeds memory '{satir}'")
                continue

            #4 basamaklı komutu iki bayta ayırıp belleğe yazıyoruz
            bellek.yaz(adres, sayi >> 8)
            bellek.yaz(adres + 1, sayi & 0xFF)
        else:
            bellek.yaz(adres, sayi)

    return bellek.kutular, hatalar