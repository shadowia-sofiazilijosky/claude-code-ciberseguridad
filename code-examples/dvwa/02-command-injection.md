# Ejemplo 2: Inyección de comandos (Capítulo 9)

## Código vulnerable (DVWA, nivel bajo)

```php
$target = $_REQUEST[ 'ip' ];
$cmd = shell_exec( 'ping  -c 4 ' . $target );
echo '<pre>{$cmd}</pre>';
```

**Problema (CWE-78):** la entrada del usuario se concatena directamente
en un comando de shell sin validar.

## Código corregido

```php
$target = $_REQUEST[ 'ip' ];
if (filter_var($target, FILTER_VALIDATE_IP)) {
    $cmd = shell_exec( 'ping -c 4 ' . escapeshellarg($target) );
    echo '<pre>{$cmd}</pre>';
} else {
    echo 'Entrada inválida.';
}
```

**Por qué funciona:** combina dos capas de defensa — validación estricta
de formato (`filter_var` con `FILTER_VALIDATE_IP`) y `escapeshellarg`
como defensa adicional, siguiendo el principio de defensa en profundidad.

## Prompt usado

```
Revisá vulnerabilities/exec/source/low.php. El objetivo legítimo de la
función es hacer ping a una IP ingresada por el usuario. Identificá por
qué la implementación actual permite inyectar comandos adicionales, y
generá una versión corregida que valide estrictamente que la entrada
sea una dirección IP válida antes de construir el comando.
```
