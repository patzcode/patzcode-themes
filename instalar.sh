#!/usr/bin/env bash
# Para quien trabaja en el repo: regenera, prueba, arma el .vsix y lo instala en el VS Code de este equipo y en su
# servidor remoto (Remote-SSH), si lo hay. Para instalar sin clonar, ver «Instalación rápida» en el README.
set -euo pipefail
cd "$(dirname "$0")"
python3 generar.py >/dev/null
python3 -m unittest discover -s tests 2>&1 | tail -1
vsix=$(python3 empaquetar.py)
if command -v code >/dev/null; then code --install-extension "$vsix" --force 2>&1 | grep -i -E 'installed|error' || true; fi
# shellcheck disable=SC2012  # rutas propias de VS Code; se quiere la más reciente
server=$(ls -td "$HOME"/.vscode-server/cli/servers/Stable-*/server/bin/code-server 2>/dev/null | head -1 || true)
if [ -n "$server" ]; then "$server" --install-extension "$vsix" --force 2>&1 | grep -i -E 'installed|error' | sed 's/^/remoto: /' || true; fi
echo "Elegir el tema: Ctrl+K Ctrl+T (Cmd+K Cmd+T en el Mac) → PatzCode Azul, Rojo o Verde (Oscuro o Claro)"
