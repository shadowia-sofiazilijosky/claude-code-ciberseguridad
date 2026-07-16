/*
  Ejemplo de regla YARA (Capítulo 10).
  Combina una cadena distintiva con un patrón de bytes específico para
  evitar falsos positivos por un único indicador débil.
*/
rule Ejemplo_Loader_Generico {
    meta:
        descripcion = "Detecta variante de loader generico (ejemplo educativo)"
        autor = "Equipo de respuesta a incidentes"

    strings:
        $s1 = "svchost_updater" ascii
        $s2 = { 6A 40 68 00 30 00 00 6A 14 8D 91 }

    condition:
        uint16(0) == 0x5A4D and any of them
}
