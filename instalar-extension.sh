#!/bin/sh
# Instala (o actualiza) PatzCode Themes en VS Code, en Linux y macOS.
#
#   curl -fsSL https://raw.githubusercontent.com/patzcode/patzcode-themes/main/instalar-extension.sh | sh
#
# Baja el .vsix de la última versión publicada en GitHub y se lo pasa al editor. No pide permisos de administrador ni
# cambia nada más. Para otro editor u otra versión:  … | sh -s -- cursor        … | sh -s -- code v1.0.0
# PATZCODE_THEMES_VSIX=<ruta a un .vsix> instala ese archivo en vez de bajarlo (para probar este script).
set -eu

REPO=https://github.com/patzcode/patzcode-themes
falla() { echo "PatzCode Themes: $*" >&2; exit 1; }

# El comando del editor: el que se pida o el primero que haya. En macOS puede existir la app sin el comando en el PATH; y en
# un equipo al que solo se entra por Remote-SSH, el único es el del servidor de VS Code.
buscar_editor() {
  if [ -n "$1" ]; then command -v "$1" || falla "no encuentro el comando «$1»."; return; fi
  for e in code code-insiders codium cursor; do command -v "$e" && return; done
  for a in "/Applications/Visual Studio Code.app" "$HOME/Applications/Visual Studio Code.app"; do
    [ -x "$a/Contents/Resources/app/bin/code" ] && echo "$a/Contents/Resources/app/bin/code" && return
  done
  # shellcheck disable=SC2012  # rutas propias de VS Code, sin caracteres raros; se quiere la más reciente
  s=$(ls -t "$HOME"/.vscode-server/cli/servers/*/server/bin/code-server 2>/dev/null | head -n 1)
  [ -n "$s" ] && echo "$s" && return
  falla "no encuentro VS Code. Instálalo o, si ya lo tienes, ábrelo y ejecuta «Shell Command: Install 'code' command in PATH»."
}

# Todo va en una función: si la descarga de este script se corta, no se ejecuta a medias
principal() {
  editor=$(buscar_editor "${1:-}")
  if [ -n "${PATZCODE_THEMES_VSIX:-}" ]; then
    [ -f "$PATZCODE_THEMES_VSIX" ] || falla "no existe $PATZCODE_THEMES_VSIX."
    echo "PatzCode Themes (archivo local) → $editor"
    "$editor" --install-extension "$PATZCODE_THEMES_VSIX" --force || falla "el editor no pudo instalarlo."
  else
    command -v curl >/dev/null || falla "hace falta curl."
    version=${2:-}
    if [ -z "$version" ]; then  # /releases/latest redirige a /releases/tag/vX.Y.Z
      version=$(curl -fsSLI -o /dev/null -w '%{url_effective}' "$REPO/releases/latest") || falla "no pude consultar la última versión."
      version=${version##*/}
    fi
    case $version in v[0-9]*) ;; *) falla "no reconozco la versión «$version»." ;; esac
    tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
    f="$tmp/patzcode-themes-${version#v}.vsix"
    echo "PatzCode Themes $version → $editor"
    curl -fsSL -o "$f" "$REPO/releases/download/$version/patzcode-themes-${version#v}.vsix" || falla "no pude bajar la versión $version."
    "$editor" --install-extension "$f" --force || falla "el editor no pudo instalarlo."
  fi
  echo "Listo. Elige el tema con Ctrl+K Ctrl+T (Cmd+K Cmd+T en el Mac) → PatzCode Azul, Rojo o Verde."
}

principal "$@"
