# Biblioteca de Prompts de Seguridad (Apéndice A)

> Estos son patrones de partida, no fórmulas mágicas. Adaptá siempre el
> contexto específico (alcance autorizado, marco de severidad propio,
> convenciones del proyecto) antes de usarlos.

## Capítulo 3 — Análisis de logs y detección

```
Analizá [archivo/fuente de logs]. Aplicá el marco de severidad definido
en CLAUDE.md. Buscá [patrón específico: fuerza bruta, escaneo,
exfiltración]. Generá una tabla con [campos relevantes] y una
recomendación de una línea por hallazgo. No modifiques ni bloquees
nada, solo analizá y reportá.
```

## Capítulo 4 — Hardening y compliance

```
Generá un script de hardening para [sistema operativo/versión] basado
en [benchmark, nivel]. El sistema es [contexto de uso]. Antes de cada
cambio, agregá un comentario con el control de referencia. No reinicies
servicios automáticamente: listá cuáles lo requieren al final.
```

## Capítulo 5 — Respuesta a incidentes

```
Correlacioná [fuentes de log] para [host/usuario] entre [ventana
horaria]. Construí una línea de tiempo unificada. No tomes ninguna
acción de contención todavía: esta es la fase de análisis.
```

## Capítulo 6 — Threat intelligence

```
Enriquecé el indicador [IOC]. Clasificalo según la Pirámide del Dolor.
Si es un TTP, mapealo contra MITRE ATT&CK con su ID. Indicá el nivel de
confianza de cualquier hipótesis de correlación o atribución.
```

## Capítulo 7 — Reconocimiento

```
Verificá que [objetivo] esté en targets.txt antes de continuar. Ejecutá
reconocimiento pasivo: [fuentes]. Organizá los hallazgos por capa de
superficie de ataque (infraestructura, aplicaciones, personas). No
ejecutes ninguna técnica activa todavía.
```

## Capítulo 8 — Análisis de vulnerabilidades

```
Analizá [salida de escáner]. Deduplicá por causa raíz. Priorizá
combinando severidad CVSS ambiental, explotación activa conocida
(catálogo KEV) y criticidad del activo. No intentes validar ningún
hallazgo explotándolo.
```

## Capítulo 9 — Revisión de código

```
Recorré los archivos que reciben parámetros de [fuente de entrada] y
verificá si se usan en [función sensible: consultas SQL, shell_exec,
includes] sin sanitización. Para cada caso, indicá archivo, línea, CWE
y la corrección específica.
```

## Capítulo 10 — Ingeniería inversa

```
Analizá las cadenas y la tabla de importaciones de [muestra]. Identificá
funciones relacionadas con red, persistencia o cifrado. Generá una
hipótesis inicial de su propósito sin ejecutar el binario todavía.
```

## Capítulo 11 — Nube e infraestructura como código

```
Esta política/configuración ([archivo]) está asociada a
[función/recurso] cuya única tarea documentada es [descripción]. Generá
la versión de mínimo privilegio equivalente, restringida exactamente a
esa acción y ese recurso.
```

## Capítulo 12 — Análisis de malware y sandboxing

```
A partir del reporte de comportamiento de [sandbox] para esta muestra,
mapeá cada acción observada contra su técnica correspondiente de MITRE
ATT&CK. Clasificá la muestra por categoría de comportamiento
(ransomware, infostealer, loader, RAT, wiper).
```

## Capítulo 13 — Criptografía y tráfico

```
Analizá [captura/configuración]. Identificá si soporta algún cipher
suite o versión de TLS considerado débil, y generá la recomendación de
configuración manteniendo compatibilidad razonable.
```

## Capítulo 14 — Integración

```
A partir de [datos de origen], para cada [condición], ejecutá [acción
vía API] en [sistema destino]. Confirmá al final cuántas acciones se
completaron exitosamente y cuáles requieren revisión manual.
```

## Capítulo 15 — Purple Team

```
Documentá la hora exacta de cada acción ejecutada durante este
ejercicio. Al finalizar, generá la línea de tiempo completa para
comparar contra la detección del equipo Blue Team en la sesión conjunta.
```

## Principios transversales

- Especificá siempre el alcance exacto (qué sistema, qué archivo, qué
  ventana temporal), nunca lo dejes implícito.
- Indicá explícitamente si la tarea es de solo análisis o si incluye
  alguna acción con efecto secundario.
- Pedí que el resultado incluya el razonamiento, no solo la conclusión.
- Referenciá el marco o convención propia del equipo (CLAUDE.md, escala
  de severidad) en lugar de dejar que el modelo invente uno nuevo cada
  vez.
- Para cualquier acción irreversible o de alto impacto, pedí
  explícitamente el modo Plan antes de la ejecución.
