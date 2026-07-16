# Ejemplo 3: Cross-Site Scripting reflejado (Capítulo 9)

## Código vulnerable (DVWA, nivel bajo)

```php
$name = $_GET[ 'name' ];
echo '<pre>Hello ' . $name . '</pre>';
```

**Problema:** la entrada del usuario se devuelve directamente en el HTML
sin codificar.

## Código corregido

```php
$name = $_GET[ 'name' ];
echo '<pre>Hello ' . htmlspecialchars($name, ENT_QUOTES, 'UTF-8') . '</pre>';
```

**Por qué funciona:** `htmlspecialchars` con `ENT_QUOTES` neutraliza los
caracteres especiales de HTML convirtiéndolos en entidades equivalentes,
de forma que cualquier marca de script se muestra como texto literal en
lugar de ejecutarse.

## Prompt usado

```
Revisá vulnerabilities/xss_r/source/low.php. Explicá por qué devolver
$name directamente en el HTML permite XSS reflejado, y generá la
versión corregida usando la función de codificación de salida
apropiada para el contexto HTML.
```
