// crackme1.c — ejercicio educativo del Capítulo 10 (sin ofuscación)
// Compilar con: gcc -O0 -o crackme1 crackme1.c
#include <stdio.h>
#include <string.h>

int main() {
    char clave[20];
    printf("Ingresá la clave: ");
    scanf("%19s", clave);
    if (strcmp(clave, "Gl3nm0re-2026") == 0) {
        printf("Clave correcta.\n");
    } else {
        printf("Clave incorrecta.\n");
    }
    return 0;
}

// Ejercicio: usá `strings crackme1` y encontrarás la clave directamente.
// Esto ilustra por qué las cadenas sensibles nunca deben quedar en
// texto plano dentro de un binario compilado.
