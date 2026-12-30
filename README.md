<p align="center">
  <img src="https://raw.githubusercontent.com/patzcode/patzcode-themes/main/icon.png" width="88" alt="Logo de PatzCode Themes">
</p>

<h1 align="center">PatzCode Themes</h1>

<p align="center">
  <b>Seis temas sobrios para VS Code: azul, rojo y verde, en oscuro y claro.</b>
</p>

![Los seis temas de PatzCode Themes: azul, rojo y verde, cada uno en oscuro y claro](https://raw.githubusercontent.com/patzcode/patzcode-themes/main/docs/temas.png)

- **Lectura cómoda:** texto en gris suave, sin blanco puro, y contraste mínimo de 4.5:1 en código y terminal.
- **Pocos colores, bien separados:** palabra clave, función, texto, número, tipo y comentario no se confunden.
- **Todo a juego:** la terminal usa la misma paleta, y hay colores para [herdr](https://github.com/herdrdev/herdr).

## Instalación

**Linux y macOS**

```bash
curl -fsSL https://raw.githubusercontent.com/patzcode/patzcode-themes/main/instalar-extension.sh | sh
```

**Windows (PowerShell)**

```powershell
irm https://raw.githubusercontent.com/patzcode/patzcode-themes/main/instalar-extension.ps1 | iex
```

Repite la línea para actualizar. Funciona con VS Code, Cursor y VSCodium. Si prefieres hacerlo a mano, baja el `.vsix` de
[Releases](https://github.com/patzcode/patzcode-themes/releases/latest) y usa *Install from VSIX…*

Después elige el tema con `Ctrl+K Ctrl+T` (`Cmd+K Cmd+T` en el Mac).

## Temas

| Tema | Carácter |
|---|---|
| **PatzCode Azul** · Oscuro y Claro | Carbón con azul acero |
| **PatzCode Rojo** · Oscuro y Claro | Carbón con el rojo de la marca; los errores van en frambuesa para no confundirse con el acento |
| **PatzCode Verde** · Oscuro y Claro | Pizarra azul verdosa, turquesa glaciar y ámbar |

**herdr:** copia el bloque de `herdr/azul.toml`, `herdr/rojo.toml` o `herdr/verde.toml` en tu `config.toml` de herdr y
recarga con `herdr server reload-config`. Cada archivo trae el modo oscuro y el claro.

## Más

- [Contribuir](https://github.com/patzcode/patzcode-themes/blob/main/CONTRIBUTING.md): cómo se generan los temas, las pruebas y cómo sale una versión
- [Cambios](https://github.com/patzcode/patzcode-themes/blob/main/CHANGELOG.md): historial de versiones
- [Seguridad](https://github.com/patzcode/patzcode-themes/blob/main/SECURITY.md): cómo avisar de un problema en privado

## Licencia

[MIT](https://github.com/patzcode/patzcode-themes/blob/main/LICENSE). Proyecto independiente de PatzCode, sin relación con Microsoft ni con herdr; las capturas usan código de ejemplo.
