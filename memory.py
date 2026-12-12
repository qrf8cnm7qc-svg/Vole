class Bellek:
    def __init__(self):
        self.boyut = 256
        self.kutular = [0] * self.boyut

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


def yukle(kutular, adres):
    return kutular[adres]


def kaydet(kutular, adres, deger):
    kutular[adres] = deger


def sabit_yukle(xy):
    return xy


def cikti_hazirla(deger, t):
    if t == 0:
        return f"{deger:02X}"

    elif t == 1:
        if deger >= 128:
            return deger - 256
        return deger

    elif t == 2:
        return chr(deger)

    elif t == 3:
        from float8 import coz
        return coz(deger)

    return None