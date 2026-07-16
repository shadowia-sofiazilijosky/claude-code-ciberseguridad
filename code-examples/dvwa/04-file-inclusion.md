# Ejemplo 4: Inclusión de archivos (Capítulo 9)

## Código vulnerable (DVWA, nivel bajo)

```php
$file = $_GET[ 'page' ];
include($file);
```

**Problema:** el parámetro `page` determina directamente qué archivo se
incluye, sin ninguna restricción.

## Código corregido

```php
$paginas_permitidas = ['include.php', 'file1.php', 'file2.php'];
$file = $_GET[ 'page' ];
if (in_array($file, $paginas_permitidas, true)) {
    include($file);
} else {
    echo 'Página no válida.';
}
```

**Por qué funciona:** cuando el conjunto de valores válidos es finito y
conocido, una lista blanca explícita es más robusta que cualquier
intento de sanitización de patrones peligrosos (../,  codificación de
URL, rutas absolutas), que nunca puede garantizar cubrir todas las
variantes posibles.

## Prompt usado

```
Revisá vulnerabilities/fi/source/low.php. Explicá el riesgo de permitir
que el parámetro 'page' determine directamente qué archivo se incluye.
Generá una versión corregida basada en una lista blanca de páginas
permitidas.
```
