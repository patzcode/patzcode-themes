#!/usr/bin/env python3
"""Pruebas de PatzCode Themes: JSON, formato de colores, ids que VS Code conoce y contraste de texto sobre fondo."""
import json, os, pathlib, re, sys, unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
HEX = re.compile(r"^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")
BUNDLE = os.environ.get("VSCODE_BUNDLE", "/usr/share/code/resources/app/out/vs/workbench/workbench.desktop.main.js")

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

def contraste(a, b):
    a, b = lum(a), lum(b)
    return (max(a, b) + .05) / (min(a, b) + .05)

NOMBRES = sorted(p.name[len("patzcode-"):-len("-color-theme.json")] for p in (RAIZ / "themes").glob("patzcode-*-color-theme.json"))


def tema(n):
    return json.loads((RAIZ / "themes" / f"patzcode-{n}-color-theme.json").read_text())

# Texto (clave) sobre fondo (clave): mínimo 4.5:1. Números de línea y guías: 3:1.
PARES = [
    ("editor.foreground", "editor.background"), ("sideBar.foreground", "sideBar.background"),
    ("tab.activeForeground", "tab.activeBackground"), ("tab.inactiveForeground", "tab.inactiveBackground"),
    ("statusBar.foreground", "statusBar.background"), ("statusBarItem.remoteForeground", "statusBarItem.remoteBackground"),
    ("activityBar.foreground", "activityBar.background"), ("activityBar.inactiveForeground", "activityBar.background"),
    ("activityBarBadge.foreground", "activityBarBadge.background"), ("titleBar.activeForeground", "titleBar.activeBackground"),
    ("list.activeSelectionForeground", "list.activeSelectionBackground"), ("list.hoverForeground", "list.hoverBackground"),
    ("button.foreground", "button.background"), ("button.secondaryForeground", "button.secondaryBackground"),
    ("badge.foreground", "badge.background"), ("input.foreground", "input.background"),
    ("input.placeholderForeground", "input.background"), ("panelTitle.activeForeground", "panel.background"),
    ("panelTitle.inactiveForeground", "panel.background"), ("descriptionForeground", "sideBar.background"),
    ("descriptionForeground", "editor.background"), ("menu.foreground", "menu.background"),
    ("menu.selectionForeground", "menu.selectionBackground"), ("quickInputList.focusForeground", "quickInputList.focusBackground"),
    ("notifications.foreground", "notifications.background"), ("textLink.foreground", "editor.background"),
    ("textLink.foreground", "sideBar.background"), ("breadcrumb.foreground", "breadcrumb.background"),
    ("gitDecoration.modifiedResourceForeground", "sideBar.background"), ("gitDecoration.untrackedResourceForeground", "sideBar.background"),
    ("gitDecoration.deletedResourceForeground", "sideBar.background"), ("list.highlightForeground", "sideBar.background"),
    ("terminal.foreground", "terminal.background"),
] + [(f"terminal.ansi{c}", "terminal.background") for c in
     ("Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White", "BrightBlack", "BrightRed", "BrightGreen", "BrightYellow",
      "BrightBlue", "BrightMagenta", "BrightCyan", "BrightWhite")]
PARES_3 = [("editorLineNumber.foreground", "editor.background"), ("gitDecoration.ignoredResourceForeground", "sideBar.background")]

class Temas(unittest.TestCase):
    def test_json_y_formato(self):
        for n in NOMBRES:
            t = tema(n)
            self.assertIn(t["type"], ("dark", "light"))
            for k, v in t["colors"].items():
                self.assertRegex(v, HEX, f"{n}: {k}")
            for r in t["tokenColors"]:
                self.assertRegex(r["settings"]["foreground"], HEX, f"{n}: {r['scope']}")

    @unittest.skipUnless(os.path.exists(BUNDLE), "sin VS Code instalado")
    def test_vscode_conoce_cada_color(self):
        with open(BUNDLE, encoding="utf-8", errors="ignore") as f: texto = f.read()
        ext = pathlib.Path(BUNDLE).parents[3] / "extensions"  # colores que registran las extensiones de serie (git)
        texto += "".join(f.read_text(errors="ignore") for f in ext.glob("*/package.json"))
        for n in NOMBRES:
            raros = [k for k in tema(n)["colors"] if f'"{k}"' not in texto]
            self.assertEqual(raros, [], f"{n}: ids que VS Code no registra")

    def test_contraste_de_texto(self):
        for n in NOMBRES:
            c = tema(n)["colors"]
            malos = [f"{a} sobre {b}: {contraste(c[a][:7], c[b][:7]):.2f}" for a, b in PARES if contraste(c[a][:7], c[b][:7]) < 4.5]
            malos += [f"{a} sobre {b}: {contraste(c[a][:7], c[b][:7]):.2f}" for a, b in PARES_3 if contraste(c[a][:7], c[b][:7]) < 3]
            self.assertEqual(malos, [], n)

    def test_contraste_del_codigo(self):
        for n in NOMBRES:
            t = tema(n); fondos = [t["colors"]["editor.background"], t["colors"]["editor.lineHighlightBackground"], t["colors"]["sideBar.background"]]
            malos = [f"{r['scope'][0]} sobre {f}: {contraste(r['settings']['foreground'], f):.2f}" for r in t["tokenColors"] for f in fondos
                     if contraste(r["settings"]["foreground"], f) < 4.5]
            self.assertEqual(malos, [], n)

    def test_el_codigo_se_distingue(self):  # palabra clave, función, texto, número y tipo no se confunden entre sí
        for n in NOMBRES:
            t = tema(n); col = {r["scope"][0]: r["settings"]["foreground"].upper() for r in t["tokenColors"]}
            claves = ["keyword", "entity.name.function", "string", "constant.numeric", "entity.name.type", "comment"]
            self.assertEqual(len({col[k] for k in claves}), len(claves), n)


class Extension(unittest.TestCase):
    def setUp(self):
        self.pkg = json.loads((RAIZ / "package.json").read_text(encoding="utf-8"))

    def test_seis_temas_declarados(self):
        temas = self.pkg["contributes"]["themes"]
        self.assertEqual(len(temas), 6)
        self.assertEqual(len(NOMBRES), 6)
        for t in temas:
            ruta = RAIZ / t["path"]
            self.assertTrue(ruta.exists(), t["path"])
            self.assertTrue(ruta.name.endswith("-color-theme.json"), t["path"])
            datos = json.loads(ruta.read_text(encoding="utf-8"))
            self.assertEqual(datos["name"], t["label"])
            self.assertEqual(t["id"], t["label"])
            self.assertEqual(datos["$schema"], "vscode://schemas/color-theme")
            self.assertEqual(t["uiTheme"], "vs-dark" if datos["type"] == "dark" else "vs")

    def test_manifiesto(self):
        for k in ("name", "displayName", "description", "version", "publisher", "license", "icon", "engines", "repository", "categories"):
            self.assertIn(k, self.pkg)
        self.assertEqual(self.pkg["categories"], ["Themes"])
        self.assertTrue((RAIZ / self.pkg["icon"]).exists())

    def test_temas_al_dia_con_el_generador(self):
        sys.path.insert(0, str(RAIZ))
        import generar
        for nombre, p in generar.PALETAS.items():
            hecho = json.dumps(generar.tema(nombre, p), indent=2, ensure_ascii=False) + "\n"
            self.assertEqual(hecho, (RAIZ / "themes" / f"patzcode-{nombre}-color-theme.json").read_text(encoding="utf-8"),
                             f"{nombre}: corre python3 generar.py")

    @unittest.skipIf(sys.version_info < (3, 11), "tomllib llega en Python 3.11")
    def test_herdr(self):
        import tomllib
        for c in ("azul", "rojo", "verde"):
            d = tomllib.loads((RAIZ / "herdr" / f"{c}.toml").read_text(encoding="utf-8"))
            for modo in ("dark", "light"):
                for k in ("accent", "text", "red", "green", "yellow", "blue", "active_row_bg", "selection_bg"):
                    self.assertRegex(d["theme"]["custom"][modo][k], HEX, f"{c} {modo} {k}")

if __name__ == "__main__":
    unittest.main(verbosity=2)
