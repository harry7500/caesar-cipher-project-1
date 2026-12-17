Caesar Cipher in C with MASM
A Caesar cipher (shift cipher) program. C handles input and output. A MASM routine
(Intel syntax, written as GCC inline assembly) does the letter shifting. The project also
includes a local web page and a phone-friendly website version.
Amal Jyothi College of Engineering, CSE, Class S1 CY, Group 6. Team: see `docs/Caesar\_Cipher\_Project\_Report.docx`.
Folder layout
Path	What it is
`src/caesar.c`	The C program with the MASM routine `shift\_char`
`server/server.py`	Small localhost server that runs the compiled program from a web page
`web/index.html`	Standalone website (works on a phone, no server needed)
`tests/test\_caesar.py`	Automatic checks: 11 encrypt/decrypt cases
`docs/`	Project report (Word)
`Makefile`	`make`, `make test`, `make run`, `make serve`
Requirements
GCC on an Intel or AMD (x86 / x86-64) computer. On Windows use MinGW-w64 or MSYS2.
Python 3 (only for the tests and the localhost server).
Not supported: Apple Silicon or other ARM computers, because the MASM routine is x86.
Build and run
```
make          # compile to build/caesar
make run      # run the program in the terminal
make test     # run the 11 checks
make serve    # start http://localhost:8000
```
Without `make`:
```
gcc src/caesar.c -o build/caesar
./build/caesar
```
Sample run:
```
1. Encrypt
2. Decrypt
Choice: 1
Enter key: 3
Enter text: Hello, World!
Encrypted: Khoor, Zruog!
```
Website version
Open `web/index.html` in any browser, including a phone. A browser cannot run x86 assembly,
so the page uses a JavaScript copy of the same steps. The C and MASM source is shown on
its second tab.
How the MASM routine works
`shift\_char(ch, key)` receives the character in `eax` and the key in `ecx`.
It compares the character with 65 to 90 (capitals) and 97 to 122 (lowercase). For a letter it
subtracts the base (65 or 97), adds the key, subtracts 26 if the result reaches 26, then adds
the base back. Any other character is returned unchanged. Decryption uses the key `26 - key`.
