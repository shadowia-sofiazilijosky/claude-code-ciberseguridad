// crackme2.c — ejercicio educativo del Capítulo 10 (ofuscación XOR simple)
// Compilar con: gcc -O0 -o crackme2 crackme2.c
#include <stdio.h>
#include <string.h>

int main() {
    unsigned char clave_cifrada[] = {
        0x66, 0x4b, 0x58, 0x51, 0x59, 0x03, 0x60, 0x60,
        0x64, 0x03, 0x71, 0x70, 0x71, 0x74
    };
    unsigned char clave_real[15];
    for (int i = 0; i < 14; i++)
        clave_real[i] = clave_cifrada[i] ^ 0x2A;
    clave_real[14] = '\0';

    char entrada[20];
    printf("Ingresá la clave: ");
    scanf("%19s", entrada);
    if (strcmp(entrada, (char*)clave_real) == 0)
        printf("Clave correcta.\n");
    else
        printf("Clave incorrecta.\n");
    return 0;
}

// Ejercicio: `strings crackme2` NO revela la clave (está cifrada).
// Necesitás desensamblar main() para encontrar el byte XOR (0x2A) y
// descifrar el arreglo. Ver solver.py para el script de automatización.
