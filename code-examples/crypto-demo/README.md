# Demostración ECB vs. CBC (Capítulo 13)

Ilustra por qué el modo de cifrado ECB filtra patrones estructurales del
texto plano, mientras que CBC con IV aleatorio no.

## Requisitos

```bash
pip install pycryptodome pillow --break-system-packages
```

## Uso

```bash
python3 ecb_vs_cbc_demo.py
```

Genera:
- `original_plano.png` — imagen geométrica de ejemplo
- `cifrado_ecb.png` — la misma imagen cifrada en modo ECB (patrón visible)
- `cifrado_cbc.png` — cifrada en modo CBC (sin patrón)
- `comparacion_ecb_cbc.png` — las tres juntas, lado a lado
