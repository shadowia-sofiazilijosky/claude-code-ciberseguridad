"""
Solver para crackme2.c (Capítulo 10).
Una vez identificado el algoritmo de ofuscación (XOR de un byte) en el
desensamblado, este script automatiza el descifrado en lugar de
calcularlo a mano.
"""

clave_cifrada = [0x66, 0x4b, 0x58, 0x51, 0x59, 0x03, 0x60, 0x60,
                  0x64, 0x03, 0x71, 0x70, 0x71, 0x74]

clave = ''.join(chr(b ^ 0x2A) for b in clave_cifrada)
print(clave)  # Gl3nm0re-XOR
