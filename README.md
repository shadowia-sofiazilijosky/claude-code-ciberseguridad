# Claude Code para Ciberseguridad — Recursos Complementarios

Repositorio de código y recursos que acompañan al libro **"Claude Code para
Ciberseguridad: Automatización ofensiva y defensiva con inteligencia
artificial"**, de Sofía Zilijosky (ShadowIA).

> ⚠️ Todo el contenido de este repositorio es **educativo**. Los ejemplos de
> código vulnerable, crackmes y reglas de detección están pensados para
> practicar en el laboratorio aislado descrito en el Capítulo 2 del libro,
> nunca contra sistemas reales sin autorización explícita.

## Estructura

```
├── lab/                  → docker-compose.yml del laboratorio (DVWA + Metasploitable)
├── code-examples/
│   ├── dvwa/             → Los 4 ejemplos reproducibles del Capítulo 9 (antes/después)
│   ├── crackmes/         → Los 2 crackmes educativos del Capítulo 10
│   └── crypto-demo/      → Demostración ECB vs CBC del Capítulo 13
├── detection-rules/      → Ejemplos de reglas YARA, Suricata y Sigma
├── templates/            → CLAUDE.md, plantillas de informes y post-mortems
└── prompts/              → Biblioteca de prompts del Apéndice A en Markdown
```

## Cómo usar este repo

1. Cloná o descargá este repositorio.
2. Levantá el laboratorio: `cd lab && docker compose up -d`
3. Copiá el `CLAUDE.md` de `templates/` a la raíz de tu propio proyecto y
   adaptalo.
4. Iniciá una sesión de Claude Code (`claude`) dentro de la carpeta del
   laboratorio y probá los prompts de `prompts/biblioteca-de-prompts.md`.

## Recursos adicionales

- 📖 El libro completo está disponible en Amazon KDP.
- 🎁 Material extra (checklists interactivas, FAQ, actualizaciones) en el
  [Bonus Vault de Notion](https://possible-cello-525.notion.site/Claude-Code-para-Ciberseguridad-Recursos-Extra-39fc447de51b81f89bcacf28dc083d59)
  — acceso exclusivo para compradores del libro.

## Licencia de uso

Este código se comparte para fines educativos junto con el libro. Podés
usarlo, modificarlo y adaptarlo libremente para tu propio aprendizaje y
trabajo. No está autorizada su reventa como producto independiente.

---

Sofía Zilijosky — ShadowIA
