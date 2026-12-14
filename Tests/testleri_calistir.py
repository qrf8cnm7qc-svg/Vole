from pathlib import Path
import subprocess
import sys

tests_klasoru = Path(__file__).resolve().parent
vole = tests_klasoru.parent / "vole.py"

for test_dosyasi in sorted(tests_klasoru.glob("*.txt")):
    test_adi = test_dosyasi.stem

    if test_adi.endswith("_beklenen"):
        continue

    beklenen_dosya = tests_klasoru / f"{test_adi}_beklenen.txt"
    if not beklenen_dosya.is_file():
        print(f"{test_adi}: KALDI (eksik dosya: {beklenen_dosya.name})")
        continue

    beklenen = beklenen_dosya.read_text(encoding="utf-8")
    sonuc = subprocess.run(
        [sys.executable, str(vole), str(test_dosyasi)],
        capture_output=True,
        text=True,
    )
    gercek = sonuc.stdout

    if gercek.rstrip("\n") == beklenen.rstrip("\n"):
        print(f"{test_adi}: GEÇTİ")
    else:
        print(f"{test_adi}: KALDI")
        print("Beklenen çıktı:")
        print(beklenen)
        print("Gerçek çıktı:")
        print(gercek)
        if sonuc.stderr:
            print(sonuc.stderr)
