# Ejemplo 1: Inyección SQL (Capítulo 9)

## Código vulnerable (DVWA, nivel bajo)

```php
$id = $_REQUEST[ 'id' ];
$query = "SELECT first_name, last_name FROM users WHERE user_id = '$id';";
$result = mysqli_query($GLOBALS["___mysqli_ston"], $query);
```

**Problema (CWE-89):** la variable `$id` se concatena directamente en la
consulta SQL sin sanitizar. Cualquier entrada que rompa la sintaxis
esperada altera la consulta ejecutada.

## Código corregido

```php
$id = $_REQUEST[ 'id' ];
$stmt = mysqli_prepare($GLOBALS["___mysqli_ston"],
    "SELECT first_name, last_name FROM users WHERE user_id = ?");
mysqli_stmt_bind_param($stmt, 's', $id);
mysqli_stmt_execute($stmt);
$result = mysqli_stmt_get_result($stmt);
```

**Por qué funciona:** las sentencias preparadas separan el dato de la
estructura de la consulta mediante un parámetro enlazado (`?`), en lugar
de concatenación de cadenas.

## Prompt usado

```
Revisá vulnerabilities/sqli/source/low.php. Explicá por qué la
construcción de la consulta es insegura, clasificá el hallazgo con su
CWE correspondiente, y generá la versión corregida usando sentencias
preparadas con mysqli, manteniendo la misma funcionalidad.
```
