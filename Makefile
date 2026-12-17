# Build and test the Caesar cipher (C + inline assembly).
# Needs GCC on an x86/x86-64 machine. On Windows use MinGW-w64 or MSYS2.
CC = gcc
OUT = build/caesar

all: $(OUT)

$(OUT): src/caesar.c
	mkdir -p build
	$(CC) -Wall -O0 src/caesar.c -o $(OUT)

test: all
	python3 tests/test_caesar.py

run: all
	./$(OUT)

serve: all
	python3 server/server.py

clean:
	rm -rf build
