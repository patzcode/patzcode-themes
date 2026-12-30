#!/usr/bin/env python3
"""Arma las vistas previas de docs/ (una por tema y una con los seis) a partir de los JSON de themes/.

Uso: python3 docs/vistas.py   (necesita Chromium de Playwright: npx playwright install chromium)
La vista es un editor de mentira con código inventado; los colores salen tal cual del tema.
"""
import html, json, pathlib, subprocess, sys, tempfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"

# Código inventado, ya dividido en (ámbito, texto). El ámbito se resuelve con los tokenColors del tema.
CODIGO = [
    [("comment", "// Calcula el total de un pedido con sus descuentos")],
    [("keyword", "import"), ("", " { "), ("variable", "redondear"), ("", " } "), ("keyword", "from"), ("", " "), ("string", "'./numeros'"), ("punctuation", ";")],
    [],
    [("keyword", "export"), ("", " "), ("keyword", "function"), ("", " "), ("entity.name.function", "totalPedido"), ("punctuation", "("),
     ("variable.parameter", "items"), ("punctuation", ": "), ("entity.name.type", "Item"), ("punctuation", "[], "),
     ("variable.parameter", "cupon"), ("punctuation", "?: "), ("entity.name.type", "string"), ("punctuation", ") {")],
    [("", "  "), ("keyword", "const"), ("", " "), ("variable", "base"), ("keyword.operator", " = "), ("variable", "items"), ("punctuation", "."),
     ("entity.name.function", "reduce"), ("punctuation", "(("), ("variable.parameter", "s"), ("punctuation", ", "), ("variable.parameter", "i"),
     ("punctuation", ") "), ("keyword.operator", "=>"), ("", " "), ("variable", "s"), ("keyword.operator", " + "), ("variable", "i"),
     ("punctuation", "."), ("variable", "precio"), ("keyword.operator", " * "), ("variable", "i"), ("punctuation", "."), ("variable", "cantidad"),
     ("punctuation", ", "), ("constant.numeric", "0"), ("punctuation", ");")],
    [("", "  "), ("keyword", "if"), ("", " "), ("punctuation", "("), ("variable", "cupon"), ("keyword.operator", " === "),
     ("string", "'VERANO'"), ("punctuation", ") "), ("keyword", "return"), ("", " "), ("entity.name.function", "redondear"),
     ("punctuation", "("), ("variable", "base"), ("keyword.operator", " * "), ("constant.numeric", "0.9"), ("punctuation", ");")],
    [("", "  "), ("keyword", "return"), ("", " "), ("variable", "base"), ("keyword.operator", " > "), ("constant.numeric", "100"),
     ("keyword.operator", " ? "), ("variable", "base"), ("keyword.operator", " - "), ("constant.numeric", "5"), ("keyword.operator", " : "),
     ("variable", "base"), ("punctuation", ";")],
    [("punctuation", "}")],
    [],
    [("keyword", "interface"), ("", " "), ("entity.name.type", "Item"), ("", " "), ("punctuation", "{"), ("", " "), ("variable", "precio"),
     ("punctuation", ": "), ("entity.name.type", "number"), ("punctuation", "; "), ("variable", "cantidad"), ("punctuation", ": "),
     ("entity.name.type", "number"), ("punctuation", " }")],
]


def color_de(tema, ambito):
    """Primer tokenColor cuyo scope sea el ámbito pedido o uno más general (como hace VS Code, simplificado)."""
    if not ambito: return tema["colors"]["editor.foreground"], ""
    mejor = None
    for r in tema["tokenColors"]:
        for s in r["scope"]:
            if ambito == s or ambito.startswith(s + "."):
                if mejor is None or len(s) > len(mejor[0]): mejor = (s, r["settings"])
    if not mejor: return tema["colors"]["editor.foreground"], ""
    return mejor[1]["foreground"], mejor[1].get("fontStyle", "")


def pagina(tema):
    c = tema["colors"]
    lineas = []
    for n, linea in enumerate(CODIGO, 1):
        partes = []
        for amb, txt in linea:
            col, est = color_de(tema, amb)
            css = f"color:{col}" + (";font-style:italic" if "italic" in est else "") + (";font-weight:600" if "bold" in est else "")
            partes.append(f'<span style="{css}">{html.escape(txt)}</span>')
        actual = n == 5
        lineas.append(f'<div class="ln{" cur" if actual else ""}"><i style="color:{c["editorLineNumber.activeForeground"] if actual else c["editorLineNumber.foreground"]}">{n}</i>{"".join(partes) or "&nbsp;"}</div>')
    archivos = [("src", True, 0), ("pedido.ts", False, 1), ("numeros.ts", False, 1), ("README.md", False, 0)]
    arbol = "".join(f'<div class="it{" sel" if i == 1 else ""}" style="padding-left:{12 + 12 * d}px">{"▾ " if carpeta else ""}{html.escape(n)}</div>'
                    for i, (n, carpeta, d) in enumerate(archivos))
    ansi = lambda k: c[f"terminal.ansi{k}"]
    return f"""<!DOCTYPE html><meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;width:880px;height:500px;font:13px/1.5 'Segoe UI',system-ui,sans-serif;background:{c['editor.background']};color:{c['foreground']};
display:grid;grid-template:30px 1fr 22px/44px 190px 1fr;overflow:hidden}}
.t{{grid-column:1/-1;background:{c['titleBar.activeBackground']};color:{c['titleBar.activeForeground']};border-bottom:1px solid {c['titleBar.border']};display:flex;align-items:center;justify-content:center;font-size:12px}}
.t b{{font-weight:500;background:{c['commandCenter.background']};border:1px solid {c['commandCenter.border']};padding:1px 60px;border-radius:5px}}
.a{{background:{c['activityBar.background']};border-right:1px solid {c['activityBar.border']};display:flex;flex-direction:column;align-items:center;gap:14px;padding-top:12px}}
.a i{{width:20px;height:20px;border:1.6px solid {c['activityBar.inactiveForeground']};border-radius:4px}}.a i.on{{border-color:{c['activityBar.foreground']};box-shadow:-12px 0 0 -10px {c['activityBar.activeBorder']}}}
.s{{background:{c['sideBar.background']};border-right:1px solid {c['sideBar.border']};color:{c['sideBar.foreground']};font-size:12.5px}}
.s h4{{margin:0;padding:8px 12px;font-size:11px;font-weight:600;letter-spacing:.05em}}.it{{padding:2px 12px}}.it.sel{{background:{c['list.activeSelectionBackground']};outline:1px solid {c['list.focusOutline']};outline-offset:-1px}}
.e{{display:flex;flex-direction:column;min-width:0}}.tabs{{display:flex;background:{c['editorGroupHeader.tabsBackground']};border-bottom:1px solid {c['editorGroupHeader.tabsBorder']};height:34px}}
.tab{{padding:7px 16px;font-size:12.5px;background:{c['tab.inactiveBackground']};color:{c['tab.inactiveForeground']};border-right:1px solid {c['tab.border']}}}
.tab.on{{background:{c['tab.activeBackground']};color:{c['tab.activeForeground']};box-shadow:inset 0 1px 0 {c['tab.activeBorderTop']}}}
.code{{flex:1;padding:8px 0;font:13px/20px 'JetBrains Mono','DejaVu Sans Mono',monospace;white-space:pre}}.ln{{padding-right:12px}}.ln i{{display:inline-block;width:42px;text-align:right;padding-right:16px;font-style:normal}}
.ln.cur{{background:{c['editor.lineHighlightBackground']}}}
.term{{height:118px;background:{c['panel.background']};border-top:1px solid {c['panel.border']};padding:4px 14px;font:12.5px/19px 'JetBrains Mono','DejaVu Sans Mono',monospace;color:{c['terminal.foreground']}}}
.term .h{{font:11px 'Segoe UI',system-ui,sans-serif;letter-spacing:.05em;color:{c['panelTitle.activeForeground']};border-bottom:1px solid {c['panelTitle.activeBorder']};display:inline-block;margin-bottom:4px;padding-bottom:2px}}
.st{{grid-column:1/-1;background:{c['statusBar.background']};color:{c['statusBar.foreground']};border-top:1px solid {c['statusBar.border']};display:flex;align-items:center;gap:16px;font-size:12px}}
.st .r{{background:{c['statusBarItem.remoteBackground']};color:{c['statusBarItem.remoteForeground']};padding:0 10px;height:100%;display:flex;align-items:center}}
</style>
<div class="t"><b>{html.escape(tema['name'])}</b></div>
<div class="a"><i class="on"></i><i></i><i></i><i></i></div>
<div class="s"><h4>EXPLORADOR</h4>{arbol}</div>
<div class="e"><div class="tabs"><div class="tab on">pedido.ts</div><div class="tab">numeros.ts</div></div>
<div class="code">{"".join(lineas)}</div>
<div class="term"><span class="h">TERMINAL</span><br><span style="color:{ansi('Green')}">✓</span> 12 pruebas pasan  <span style="color:{ansi('Yellow')}">⚠</span> 1 aviso  <span style="color:{ansi('Red')}">✗</span> 0 errores<br>
<span style="color:{ansi('Cyan')}">~/tienda</span> <span style="color:{ansi('Blue')}">main</span> <span style="color:{ansi('Magenta')}">$</span> npm test</div></div>
<div class="st"><span class="r">⌥ remoto</span><span>main</span><span>0 ⚠ 1</span><span style="margin-left:auto;margin-right:12px">TypeScript · UTF-8</span></div>"""


def main():
    temas = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((RAIZ / "themes").glob("*-color-theme.json"))]
    orden = {f"PatzCode {c} {m}": i for i, (c, m) in enumerate((c, m) for c in ("Azul", "Rojo", "Verde") for m in ("Oscuro", "Claro"))}
    temas.sort(key=lambda t: orden[t["name"]])
    with tempfile.TemporaryDirectory() as tmp:
        pares = []
        for t in temas:
            slug = t["name"].lower().replace(" ", "-")
            f = pathlib.Path(tmp) / f"{slug}.html"; f.write_text(pagina(t), encoding="utf-8")
            pares.append((str(f), str(DOCS / f"{slug}.png")))
        js = pathlib.Path(tmp) / "shot.js"
        js.write_text("""
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 880, height: 500 }, deviceScaleFactor: 2 });
  for (const [h, o] of JSON.parse(process.argv[2])) { await p.goto('file://' + h); await p.screenshot({ path: o }); }
  await b.close(); })();""", encoding="utf-8")
        subprocess.run(["node", str(js), json.dumps(pares)], check=True)
    # mosaico de los seis (3 filas: azul, rojo, verde; oscuro a la izquierda)
    from PIL import Image
    ims = [Image.open(o) for _, o in pares]
    w, h = ims[0].size; m = 24
    mos = Image.new("RGB", (2 * w + 3 * m, 3 * h + 4 * m), "#0D0F11")
    for i, im in enumerate(ims): mos.paste(im, (m + (i % 2) * (w + m), m + (i // 2) * (h + m)))
    mos.resize((mos.width // 2, mos.height // 2), Image.LANCZOS).save(DOCS / "temas.png", optimize=True)
    for _, o in pares:  # las individuales a 1x en el repo, para que pesen poco
        im = Image.open(o); im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(o, optimize=True)
    print("vistas en docs/:", ", ".join(pathlib.Path(o).name for _, o in pares), "y temas.png")


if __name__ == "__main__":
    sys.exit(main())
