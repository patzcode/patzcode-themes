# PatzCode Themes

Seis temas sobrios para VS Code en una sola extensión: **azul**, **rojo** y **verde**, cada uno en **oscuro** y **claro**.

![Los seis temas de PatzCode Themes](https://raw.githubusercontent.com/patzcode/patzcode-themes/main/docs/temas.png)

- Texto principal en gris suave, sin blanco puro, para no deslumbrar.
- Texto, código y colores de terminal con contraste mínimo de **4.5:1** (números de línea, 3:1). Lo comprueban las pruebas.
- Pocos colores y bien separados: palabra clave, función, texto, número, tipo y comentario no se confunden entre sí.
- Terminal de la misma paleta, y colores a juego para [herdr](https://github.com/herdrdev/herdr).

| Tema | Carácter |
|---|---|
| **PatzCode Azul** Oscuro · Claro | Carbón con azul acero |
| **PatzCode Rojo** Oscuro · Claro | Carbón con el rojo de la marca; los errores van en frambuesa para no confundirse con el acento |
| **PatzCode Verde** Oscuro · Claro | Pizarra azul verdosa, turquesa glaciar y ámbar |

## Instalación

**Marketplace de VS Code:** próximamente.

**Instalación rápida** (baja la última versión publicada en GitHub y la instala en VS Code, Cursor o VSCodium):

```sh
# Linux y macOS
curl -fsSL https://raw.githubusercontent.com/patzcode/patzcode-themes/main/instalar-extension.sh | sh
```

```powershell
# Windows (PowerShell)
irm https://raw.githubusercontent.com/patzcode/patzcode-themes/main/instalar-extension.ps1 | iex
```

**A mano:** baja `patzcode-themes-<versión>.vsix` de [Releases](https://github.com/patzcode/patzcode-themes/releases) y ejecuta
`code --install-extension patzcode-themes-<versión>.vsix`.

Después: `Ctrl+K Ctrl+T` (`Cmd+K Cmd+T` en Mac) → **PatzCode Azul**, **Rojo** o **Verde**, Oscuro o Claro.

## herdr

Copia el bloque de `herdr/azul.toml`, `herdr/rojo.toml` o `herdr/verde.toml` en tu `config.toml` de herdr y recarga con
`herdr server reload-config`. Cada archivo trae el modo oscuro y el claro.

## Desarrollo

Los temas y los colores de herdr salen de una sola paleta en `generar.py`; no se editan los JSON a mano.

```sh
python3 generar.py                      # escribe themes/*-color-theme.json y herdr/*.toml
python3 -m unittest discover -s tests   # JSON, contraste, manifiesto y herdr
python3 empaquetar.py                   # arma patzcode-themes-<versión>.vsix
python3 docs/vistas.py                  # vuelve a sacar las vistas previas (necesita Playwright)
```

Una versión nueva: sube `version` en `package.json`, agrega su entrada en `CHANGELOG.md` y crea la etiqueta `vX.Y.Z`.
GitHub Actions corre las pruebas y publica el `.vsix` en Releases.

## Licencia

[MIT](https://github.com/patzcode/patzcode-themes/blob/main/LICENSE) © 2026 PatzCode
