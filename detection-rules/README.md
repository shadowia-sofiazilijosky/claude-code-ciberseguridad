# Reglas de detección de ejemplo

Estas reglas son **ilustrativas** (usadas como ejemplo en los Capítulos
10 y 13 del libro). Antes de usarlas en un entorno real:

1. Reemplazá los indicadores de ejemplo (hashes, cadenas, JA3) por los
   que corresponden a tu propia investigación.
2. Probá siempre en un entorno de staging antes de desplegar en
   producción, para evitar falsos positivos masivos.
3. Documentá la fuente y el nivel de confianza de cada indicador,
   siguiendo el marco del Capítulo 6.

## Archivos

- `ejemplo.yar` — regla YARA combinando cadena + patrón de bytes
- `ejemplo-suricata.rules` — regla de detección de red basada en JA3
