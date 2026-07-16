# Laboratorio (Capítulo 2)

## Requisitos
- Docker y Docker Compose instalados (gratuito).

## Uso

```bash
cd lab
docker compose up -d
```

- DVWA quedará disponible en `http://localhost:8080`
- Metasploitable corre en la misma red aislada `lab-net`, sin exposición
  de puertos al host (accedé a él desde dentro de la red de Docker si
  necesitás interactuar directamente).

## Siguiente paso

Copiá `templates/CLAUDE.md` y `templates/targets.txt` (de la raíz del
repo) a esta carpeta, ajustalos, y arrancá una sesión:

```bash
claude
```
