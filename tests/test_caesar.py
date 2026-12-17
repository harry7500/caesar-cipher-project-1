"""Runs the compiled C + assembly program on known inputs and checks the output.

Usage (from the project folder):  make test
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "..", "build", "caesar.exe" if os.name == "nt" else "caesar")

# (mode, key, input text, expected output). Mode 1 = encrypt, 2 = decrypt.
CASES = [
    (1, 3, "Hello, World!", "Khoor, Zruog!"),
    (2, 3, "Khoor, Zruog!", "Hello, World!"),
    (1, 0, "No change", "No change"),
    (1, 26, "Full circle", "Full circle"),
    (1, 13, "ROT13 Test", "EBG13 Grfg"),
    (1, 1, "xyz XYZ", "yza YZA"),
    (2, 1, "yza YZA", "xyz XYZ"),
    (1, -3, "Khoor", "Hello"),
    (1, 29, "abc", "def"),
    (1, 5, "1234 !@#$ 99", "1234 !@#$ 99"),
    (1, 7, "", ""),
]


def run(mode, key, text):
    stdin = f"{mode}\n{key}\n{text}\n"
    out = subprocess.run([EXE], input=stdin, capture_output=True, text=True, timeout=5).stdout
    label = "Encrypted: " if mode == 1 else "Decrypted: "
    return out.rsplit(label, 1)[-1].rstrip("\r\n")


def main():
    if not os.path.exists(EXE):
        sys.exit("Program not built. Run: make")
    failed = 0
    for mode, key, text, expected in CASES:
        got = run(mode, key, text)
        ok = got == expected
        failed += not ok
        name = "encrypt" if mode == 1 else "decrypt"
        print(f"{'PASS' if ok else 'FAIL'}  {name:7} key={key:<3} {text!r:20} -> {got!r}")
    print(f"\n{len(CASES) - failed}/{len(CASES)} tests passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
