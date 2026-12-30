# Trabajar en patzcode-themes

Qué es y cómo se instala está en el [README](README.md). Esto es lo otro: cómo se generan los temas, cómo probar un
cambio y cómo sale una versión.

## Requisitos

- Python 3.9 o más nuevo, solo con la biblioteca estándar.
- VS Code, para probar los temas. Playwright solo si vuelves a sacar las vistas previas.

## Una sola paleta

Los seis temas y los colores de herdr salen de `generar.py`: no se editan los JSON a mano.

| Qué | Comando |
|---|---|
| Escribir `themes/*-color-theme.json` y `herdr/*.toml` | `python3 generar.py` |
| Pruebas: JSON, contraste, manifiesto y herdr | `python3 -m unittest discover -s tests` |
| Armar el `.vsix` | `python3 empaquetar.py` |
| Armar e instalar (local y Remote-SSH) | `./instalar.sh` |
| Volver a sacar las vistas previas | `python3 docs/vistas.py` |

Después de instalar, recarga la ventana: *Developer: Reload Window*.

## Probar un cambio

El CI corre las pruebas, vuelve a generar los temas y falla si los JSON del repo no coinciden con `generar.py`, y revisa
los instaladores con shellcheck. Antes de subir, corre lo mismo en tu máquina.

## Una versión nueva

Sube `version` en `package.json`, agrega su entrada al comienzo de `CHANGELOG.md` y crea la etiqueta `vX.Y.Z`. GitHub
Actions corre las pruebas y publica el `.vsix` en Releases, que es lo que bajan los instaladores de una línea.
