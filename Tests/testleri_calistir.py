import subprocess
import sys

from pathlib import Path

tests_klasoru = Path(__file__).resolve().parent
beklenen = (tests_klasoru / "farkli_usler_beklenen.txt").read_text(encoding="utf-8")

sonuc = subprocess.run(
    [sys.executable, str(tests_klasoru.parent / "vole.py"),
     str(tests_klasoru / "farkli_usler.txt")],
    capture_output=True,
    text=True,
)
gercek = sonuc.stdout

if gercek.rstrip("\n") == beklenen.rstrip("\n"):
    print("farkli_usler: GEÇTİ")
else:
    print("farkli_usler: KALDI")
    print("Beklenen çıktı:")
    print(beklenen)
    print("Gerçek çıktı:")
    print(gercek)
