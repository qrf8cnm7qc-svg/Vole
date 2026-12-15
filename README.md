# Vole Makinesi Simülatörü

Bu proje İstanbul Sağlık ve Teknoloji Üniversitesi Bilgisayar
Mühendisliği Bölümü, Bilgisayar Mühendisliğine Giriş dersi
kapsamında geliştirilmiştir.

Projenin amacı Vole makinesinin çalışma mantığını Python
kullanarak simüle etmektir.

## Özellikler

- 256 bayt bellek ve 16 yazmaç
- 1-F arasındaki işlem kodları
- Tam sayı ve kayan nokta işlemleri
- Program dosyalarını okuma ve çalıştırma
- Hatalı satırların tespit edilmesi
- Komutların adım adım izlenmesi

## Dosyalar

- `memory.py`: Bellek yönetimi ve dosya okuma işlemleri.
- `cpu.py`: Makine komutlarının işlenmesi.
- `float8.py`: 8 bitlik kayan nokta işlemleri.
- `vole.py`: Ana program ve çıktı işlemleri.
- `tests/`: Test programları ve beklenen sonuçlar.

## Kurulum

Bilgisayarınızda Python 3 kurulu olması yeterlidir.

```bash
git clone https://github.com/qrf8cnm7qc-svg/Vole.git
cd Vole
```

## Kullanım

Programı çalıştırmak için:

```bash
python vole.py tests/A_bellek.txt
```

Komutları adım adım görmek için:

```bash
python vole.py tests/A_bellek.txt --trace
```

Başlangıç adresini belirlemek için:

```bash
python vole.py tests/A_bellek.txt --start 00
```

Tüm testleri çalıştırmak için:

```bash
python tests/testleri_calistir.py
```

Windows'ta python komutu yerine py komutu da kullanılabilir.

## Proje Ekibi

- Arda Vural
- Harun İncedere
- Hayrettin Ege Çetin

İstanbul Sağlık ve Teknoloji Üniversitesi

Bilgisayar Mühendisliği - 1. Sınıf

2026-2027 Güz Dönemi
