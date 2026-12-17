#include <stdio.h>
#include <string.h>

/* MASM routine (Intel syntax): shifts one letter by 'key' (0-25), leaves non-letters alone */
__attribute__((noinline))
int shift_char(int ch, int key)
{
    __asm__ __volatile__(
        ".intel_syntax noprefix\n"
        "cmp eax, 65\n"
        "jl end%=\n"
        "cmp eax, 90\n"
        "jle upper%=\n"
        "cmp eax, 97\n"
        "jl end%=\n"
        "cmp eax, 122\n"
        "jg end%=\n"
        "sub eax, 97\n"
        "add eax, ecx\n"
        "cmp eax, 26\n"
        "jl lowdone%=\n"
        "sub eax, 26\n"
        "lowdone%=:\n"
        "add eax, 97\n"
        "jmp end%=\n"
        "upper%=:\n"
        "sub eax, 65\n"
        "add eax, ecx\n"
        "cmp eax, 26\n"
        "jl updone%=\n"
        "sub eax, 26\n"
        "updone%=:\n"
        "add eax, 65\n"
        "end%=:\n"
        ".att_syntax prefix\n"
        : "+a"(ch)
        : "c"(key)
        : "cc"
    );
    return ch;
}

int main(void)
{
    char text[256];
    int key, choice, i;

    printf("1. Encrypt\n2. Decrypt\nChoice: ");
    scanf("%d", &choice);
    printf("Enter key: ");
    scanf("%d", &key);
    getchar();

    printf("Enter text: ");
    fgets(text, sizeof(text), stdin);
    text[strcspn(text, "\n")] = '\0';

    key = ((key % 26) + 26) % 26;
    if (choice == 2)
        key = (26 - key) % 26;

    for (i = 0; text[i] != '\0'; i++)
        text[i] = (char)shift_char(text[i], key);

    printf("%s: %s\n", choice == 1 ? "Encrypted" : "Decrypted", text);
    return 0;
}
