#!/usr/bin/env python3
"""Genera los 6 temas de PatzCode Themes (azul, rojo y verde; oscuro y claro) y los colores de herdr.

Uso: python3 generar.py   → escribe themes/*-color-theme.json y herdr/*.toml
"""
import json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent

PALETAS = {
    # azul: carbón con azul acero; el rojo de la marca no entra: en el editor se lee como error
    "azul-oscuro": dict(kind="dark", bg="#1B1F23", side="#1F2429", chrome="#16191D", sel="#2B3F4E", cur="#22272D", line="#2C333A",
                   fg="#E3E6E8", dim="#8D969E", num2="#6B757E", accent="#4E9BCD", kw="#7DB6E0", fn="#A9D1EC", str="#D9B67C",
                   num="#C3A3E0", type="#86C2B4", com="#8C969F", green="#8FC79A", err="#E8877B", status="#1F3442", statusFg="#CFE3F1",
                   onAccent="#101316", hover="#252B31", black="#2E353C"),
    "azul-claro": dict(kind="light", bg="#FAFBFC", side="#F0F3F6", chrome="#E7ECF0", sel="#CFE3F1", cur="#EEF3F7", line="#D5DCE2",
                   fg="#1B1F23", dim="#56616B", num2="#76818B", accent="#22618C", kw="#1D5A85", fn="#2B6E9C", str="#875A00",
                   num="#7E3FA0", type="#2D6F61", com="#5E6973", green="#3A7136", err="#B3362B", status="#22618C", statusFg="#FFFFFF", remote="#1B1F23",
                   onAccent="#FFFFFF", hover="#E4EAEF", black="#3C454D"),
    # rojo: carbón con el rojo del logo (#D62822); los errores van en frambuesa para no confundirse con el acento
    "rojo-oscuro": dict(kind="dark", bg="#17191C", side="#1B1E22", chrome="#121417", sel="#4A2826", cur="#1F2226", line="#2C3035",
                   fg="#E6E3E1", dim="#9AA3AB", num2="#6B737A", accent="#F0625A", kw="#F08A7E", fn="#A9C7DE", str="#D9B67C",
                   num="#C3A3E0", type="#86C2B4", com="#8C969F", green="#8FC79A", err="#FF7A9A", status="#3A1A19", statusFg="#F4D6D2",
                   onAccent="#14171A", hover="#23262A", black="#2E3237"),
    "rojo-claro": dict(kind="light", bg="#FBFAFA", side="#F4F1F0", chrome="#ECE7E6", sel="#F6D3CF", cur="#F7EFEE", line="#E0D8D6",
                   fg="#14171A", dim="#5A6168", num2="#7A8188", accent="#C42520", kw="#A3201B", fn="#22618C", str="#875A00",
                   num="#7E3FA0", type="#2D6F61", com="#5E6973", green="#3A7136", err="#C2185B", status="#C42520", statusFg="#FFFFFF", remote="#14171A",
                   onAccent="#FFFFFF", hover="#EFE8E7", black="#3C454D"),

    # verde: pizarra azul verdosa, turquesa glaciar y ámbar (antes «Fiordo»)

    "verde-oscuro": dict(kind="dark", bg="#0F1A1F", side="#13212A", chrome="#0B1418", sel="#1E3440", cur="#14252D", line="#1C2C34",
                   fg="#D3DFE2", dim="#7F959D", num2="#627B84", accent="#5FC7B8", kw="#7AA7E6", fn="#5FC7B8", str="#E8B05C",
                   num="#E07A86", err="#E07A86", type="#B39DDB", com="#7A929A", green="#9BCB8F", status="#1E4D57", statusFg="#D3EFEA",
                   onAccent="#0B1418", hover="#182A33", black="#24343C"),
    "verde-claro": dict(kind="light", bg="#F6F8F7", side="#EAEFED", chrome="#E1E8E6", sel="#D7E8E4", cur="#EAF2F0", line="#D3DDDA",
                   fg="#1E2B30", dim="#56676D", num2="#738690", accent="#0B7166", kw="#2C5FB3", fn="#0B7166", str="#985800",
                   num="#B0344A", err="#B0344A", type="#6A4FB0", com="#5E6F75", green="#3A7136", status="#0B7166", statusFg="#FFFFFF",
                   onAccent="#FFFFFF", hover="#E2EAE8", black="#3B4A50"),
}

# Tintas de los temas claros que no salen de la paleta (puntuación, texto sobre el ámbar de depuración, blanco brillante)
for n, (punct, dbg, bw) in {"azul-claro": ("#46505A", "#1B1F23", "#101316"), "rojo-claro": ("#46505A", "#1B1F23", "#101316"),
                            "verde-claro": ("#4A5A60", "#1E2B30", "#0B1418")}.items():
    PALETAS[n].update(punct=punct, dbgFg=dbg, brightW=bw)
for n in PALETAS:
    PALETAS[n].setdefault("punct", PALETAS[n]["dim"])

def etiqueta(nombre):  # "azul-oscuro" → "PatzCode Azul Oscuro"
    return "PatzCode " + " ".join(w.capitalize() for w in nombre.split("-"))

def a(c, alpha):  # color con transparencia, #RRGGBBAA
    return c + alpha

def mezcla(c1, c2, t):  # c1 llevado un t (0–1) hacia c2
    x = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; y = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(u + (v - u) * t):02X}" for u, v in zip(x, y))

def tema(nombre, p):
    d = p["kind"] == "dark"
    colores = {
        "foreground": p["fg"], "descriptionForeground": p["dim"], "focusBorder": p["accent"], "selection.background": a(p["accent"], "55"),
        "widget.border": p["line"], "widget.shadow": "#00000055" if d else "#00000022", "icon.foreground": p["dim"],
        "textLink.foreground": p["accent"], "textLink.activeForeground": p["kw"], "textPreformat.foreground": p["str"],
        "textBlockQuote.background": p["side"], "textBlockQuote.border": p["accent"], "textCodeBlock.background": p["side"],
        "errorForeground": p["err"],
        "titleBar.activeBackground": p["chrome"], "titleBar.activeForeground": p["fg"], "titleBar.inactiveBackground": p["chrome"],
        "titleBar.inactiveForeground": p["dim"], "titleBar.border": p["line"],
        "commandCenter.background": p["side"], "commandCenter.foreground": p["fg"], "commandCenter.border": p["line"],
        "activityBar.background": p["chrome"], "activityBar.foreground": p["fg"], "activityBar.inactiveForeground": p["dim"],
        "activityBar.activeBorder": p["accent"], "activityBar.border": p["line"], "activityBarBadge.background": p["accent"],
        "activityBarBadge.foreground": p["onAccent"],
        "sideBar.background": p["side"], "sideBar.foreground": p["fg"], "sideBar.border": p["line"], "sideBarTitle.foreground": p["fg"],
        "sideBarSectionHeader.background": p["side"], "sideBarSectionHeader.foreground": p["fg"], "sideBarSectionHeader.border": p["line"],
        "list.activeSelectionBackground": p["sel"], "list.activeSelectionForeground": p["fg"], "list.inactiveSelectionBackground": p["sel"],
        "list.inactiveSelectionForeground": p["fg"], "list.hoverBackground": p["hover"], "list.hoverForeground": p["fg"],
        "list.focusOutline": p["accent"], "list.highlightForeground": p["accent"], "list.errorForeground": p["err"],
        "list.warningForeground": p["str"], "tree.indentGuidesStroke": p["line"],
        "editorGroupHeader.tabsBackground": p["chrome"], "editorGroupHeader.tabsBorder": p["line"], "editorGroup.border": p["line"],
        "tab.activeBackground": p["bg"], "tab.activeForeground": p["fg"], "tab.inactiveBackground": p["chrome"], "tab.inactiveForeground": p["dim"],
        "tab.activeBorderTop": p["accent"], "tab.border": p["line"], "tab.hoverBackground": p["hover"], "tab.unfocusedActiveForeground": p["dim"],
        "tab.unfocusedActiveBorderTop": p["line"], "breadcrumb.foreground": p["dim"], "breadcrumb.focusForeground": p["fg"],
        "breadcrumb.background": p["bg"],
        "editor.background": p["bg"], "editor.foreground": p["fg"], "editorLineNumber.foreground": p["num2"],
        "editorLineNumber.activeForeground": p["fg"], "editorCursor.foreground": p["accent"], "editor.lineHighlightBackground": p["cur"],
        "editor.lineHighlightBorder": "#00000000", "editor.selectionBackground": a(p["accent"], "40" if d else "33"),
        "editor.inactiveSelectionBackground": a(p["accent"], "22"), "editor.selectionHighlightBackground": a(p["accent"], "22"),
        "editor.wordHighlightBackground": a(p["kw"], "26"), "editor.wordHighlightStrongBackground": a(p["kw"], "3A"),
        "editor.findMatchBackground": a(p["str"], "66"), "editor.findMatchHighlightBackground": a(p["str"], "33"),
        "editor.findMatchBorder": p["str"], "editorBracketMatch.background": a(p["accent"], "22"), "editorBracketMatch.border": p["accent"],
        "editorWhitespace.foreground": p["line"], "editorIndentGuide.background1": p["line"], "editorIndentGuide.activeBackground1": p["num2"],
        "editorRuler.foreground": p["line"], "editorCodeLens.foreground": p["dim"], "editorLink.activeForeground": p["accent"],
        "editorError.foreground": p["err"], "editorWarning.foreground": p["str"], "editorInfo.foreground": p["kw"], "editorHint.foreground": p["accent"],
        "editorGutter.addedBackground": p["green"], "editorGutter.modifiedBackground": p["kw"], "editorGutter.deletedBackground": p["err"],
        "editorOverviewRuler.border": p["line"], "editorOverviewRuler.errorForeground": p["err"], "editorOverviewRuler.warningForeground": p["str"],
        "editorWidget.background": p["side"], "editorWidget.foreground": p["fg"], "editorWidget.border": p["line"],
        "editorHoverWidget.background": p["side"], "editorHoverWidget.border": p["line"], "editorSuggestWidget.background": p["side"],
        "editorSuggestWidget.border": p["line"], "editorSuggestWidget.foreground": p["fg"], "editorSuggestWidget.selectedBackground": p["sel"],
        "editorSuggestWidget.highlightForeground": p["accent"], "editorStickyScroll.background": p["bg"],
        "peekView.border": p["accent"], "peekViewEditor.background": p["side"], "peekViewResult.background": p["chrome"],
        "peekViewTitle.background": p["chrome"],
        "diffEditor.insertedTextBackground": a(p["green"], "26"), "diffEditor.removedTextBackground": a(p["err"], "26"),
        "diffEditor.insertedLineBackground": a(p["green"], "14"), "diffEditor.removedLineBackground": a(p["err"], "14"),
        "panel.background": p["bg"], "panel.border": p["line"], "panelTitle.activeBorder": p["accent"], "panelTitle.activeForeground": p["fg"],
        "panelTitle.inactiveForeground": p["dim"], "panelSectionHeader.background": p["side"],
        "statusBar.background": p["status"], "statusBar.foreground": p["statusFg"], "statusBar.border": p["line"],
        "statusBar.noFolderBackground": p["status"], "statusBar.debuggingBackground": p["str"], "statusBar.debuggingForeground": p["onAccent"] if d else p["dbgFg"],
        "statusBarItem.remoteBackground": p.get("remote", p["accent"]), "statusBarItem.remoteForeground": p["onAccent"], "statusBarItem.hoverBackground": "#FFFFFF22", "statusBarItem.hoverForeground": p["statusFg"],
        "statusBarItem.activeBackground": "#FFFFFF33", "statusBarItem.compactHoverBackground": "#FFFFFF22",
        "statusBarItem.remoteHoverBackground": mezcla(p.get("remote", p["accent"]), "#FFFFFF" if d else "#000000", .14), "statusBarItem.remoteHoverForeground": p["onAccent"],
        "input.background": p["chrome"] if d else "#FFFFFF", "input.foreground": p["fg"], "input.border": p["line"],
        "input.placeholderForeground": p["dim"], "inputOption.activeBorder": p["accent"], "inputOption.activeBackground": a(p["accent"], "33"),
        "inputValidation.errorBorder": p["err"], "inputValidation.warningBorder": p["str"],
        "dropdown.background": p["side"], "dropdown.border": p["line"], "dropdown.foreground": p["fg"],
        "checkbox.background": p["chrome"] if d else "#FFFFFF", "checkbox.border": p["dim"], "checkbox.foreground": p["fg"],
        # hover: el mismo color, un poco más claro en oscuro y más oscuro en claro (antes tomaba el color de las funciones)
        "button.background": p["accent"], "button.foreground": p["onAccent"],
        "button.hoverBackground": mezcla(p["accent"], "#FFFFFF" if d else "#000000", .14),
        "button.secondaryBackground": p["sel"], "button.secondaryForeground": p["fg"],
        "button.secondaryHoverBackground": mezcla(p["sel"], p["fg"], .12),
        "badge.background": p["sel"], "badge.foreground": p["fg"], "progressBar.background": p["accent"],
        "scrollbarSlider.background": a(p["dim"], "33"), "scrollbarSlider.hoverBackground": a(p["dim"], "55"), "scrollbarSlider.activeBackground": a(p["dim"], "77"),
        "menu.background": p["side"], "menu.foreground": p["fg"], "menu.selectionBackground": p["sel"], "menu.selectionForeground": p["fg"],
        "menu.separatorBackground": p["line"], "menu.border": p["line"],
        "quickInput.background": p["side"], "quickInput.foreground": p["fg"], "quickInputList.focusBackground": p["sel"],
        "quickInputList.focusForeground": p["fg"], "pickerGroup.foreground": p["accent"], "pickerGroup.border": p["line"],
        "notifications.background": p["side"], "notifications.foreground": p["fg"], "notifications.border": p["line"],
        "notificationCenterHeader.background": p["chrome"], "notificationsErrorIcon.foreground": p["err"],
        "notificationsWarningIcon.foreground": p["str"], "notificationsInfoIcon.foreground": p["kw"],
        "gitDecoration.modifiedResourceForeground": p["str"], "gitDecoration.untrackedResourceForeground": p["green"],
        "gitDecoration.addedResourceForeground": p["green"], "gitDecoration.deletedResourceForeground": p["err"],
        "gitDecoration.ignoredResourceForeground": p["num2"], "gitDecoration.conflictingResourceForeground": p["type"],
        "terminal.background": p["bg"], "terminal.foreground": p["fg"], "terminalCursor.foreground": p["accent"],
        "terminal.selectionBackground": a(p["accent"], "40"), "terminal.border": p["line"],
        "terminal.ansiBlack": p["black"], "terminal.ansiRed": p["err"], "terminal.ansiGreen": p["green"], "terminal.ansiYellow": p["str"],
        "terminal.ansiBlue": p["kw"], "terminal.ansiMagenta": p["type"], "terminal.ansiCyan": p["accent"], "terminal.ansiWhite": p["fg"],
        "terminal.ansiBrightBlack": p["dim"], "terminal.ansiBrightRed": p["err"], "terminal.ansiBrightGreen": p["green"],
        "terminal.ansiBrightYellow": p["str"], "terminal.ansiBrightBlue": p["kw"], "terminal.ansiBrightMagenta": p["type"],
        "terminal.ansiBrightCyan": p["accent"], "terminal.ansiBrightWhite": "#FFFFFF" if d else p["brightW"],
        "charts.foreground": p["fg"], "charts.lines": p["line"], "charts.blue": p["kw"], "charts.green": p["green"], "charts.yellow": p["str"],
        "charts.orange": p["str"], "charts.red": p["err"], "charts.purple": p["type"],
        "minimap.selectionHighlight": a(p["accent"], "66"), "minimapGutter.addedBackground": p["green"],
        "minimapGutter.modifiedBackground": p["kw"], "minimapGutter.deletedBackground": p["err"],
        "welcomePage.tileBackground": p["side"], "walkThrough.embeddedEditorBackground": p["side"],
        "settings.headerForeground": p["fg"], "settings.modifiedItemIndicator": p["accent"],
    }
    T = lambda scope, color, style=None: {"scope": scope, "settings": {"foreground": color, **({"fontStyle": style} if style is not None else {})}}
    tokens = [
        T(["comment", "punctuation.definition.comment"], p["com"], "italic"),
        T(["string", "string.template", "punctuation.definition.string"], p["str"]),
        T(["constant.character.escape", "string.regexp"], p["accent"]),
        T(["constant.numeric", "constant.language", "constant.other", "variable.other.constant", "support.constant"], p["num"]),
        T(["keyword", "storage", "storage.type", "storage.modifier", "keyword.control", "keyword.operator.new", "keyword.operator.expression"], p["kw"]),
        T(["keyword.operator", "punctuation"], p["dim"] if d else p["punct"]),
        T(["entity.name.function", "support.function", "meta.function-call entity.name.function", "variable.function"], p["fn"]),
        T(["entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.inherited-class", "storage.type.primitive"], p["type"]),
        T(["variable", "variable.other", "meta.definition.variable"], p["fg"]),
        T(["variable.parameter"], p["fg"], "italic"),
        T(["variable.language", "variable.language.this", "variable.language.self"], p["kw"], "italic"),
        T(["entity.name.tag"], p["kw"]), T(["entity.other.attribute-name"], p["type"]),
        T(["support.type.property-name", "meta.object-literal.key"], p["fg"]),
        T(["entity.name.namespace", "entity.name.module"], p["type"]),
        T(["markup.heading", "entity.name.section"], p["accent"], "bold"),
        T(["markup.bold"], p["fg"], "bold"), T(["markup.italic"], p["fg"], "italic"),
        T(["markup.inline.raw", "markup.fenced_code"], p["str"]), T(["markup.underline.link", "string.other.link"], p["kw"]),
        T(["markup.quote"], p["dim"], "italic"), T(["markup.list punctuation.definition.list"], p["accent"]),
        T(["markup.inserted", "meta.diff.header.to-file"], p["green"]), T(["markup.deleted", "meta.diff.header.from-file"], p["err"]),
        T(["markup.changed"], p["str"]), T(["invalid"], p["err"], "underline"),
        T(["meta.decorator", "entity.name.function.decorator"], p["str"]),
    ]
    sem = {"variable.readonly": p["num"], "parameter": {"foreground": p["fg"], "italic": True}, "property": p["fg"],
           "function": p["fn"], "method": p["fn"], "type": p["type"], "class": p["type"], "interface": p["type"],
           "enumMember": p["num"], "namespace": p["type"], "keyword": p["kw"], "comment": {"foreground": p["com"], "italic": True},
           "string": p["str"], "number": p["num"], "decorator": p["str"]}
    return {"$schema": "vscode://schemas/color-theme", "name": etiqueta(nombre), "type": p["kind"],
            "semanticHighlighting": True, "colors": colores, "tokenColors": tokens, "semanticTokenColors": sem}


def mezcla(c1, c2, t):  # c2 sobre c1 con opacidad t
    a, b = (int(c1[i:i + 2], 16) for i in (1, 3, 5)), (int(c2[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def herdr():  # colores de herdr (panel izquierdo, fila activa, acento): un archivo por color, con modo oscuro y claro
    d = RAIZ / "herdr"; d.mkdir(exist_ok=True)
    for color in ("azul", "rojo", "verde"):
        txt = f"# PatzCode {color.capitalize()}: colores de herdr, generados por generar.py\n"
        for modo, n in (("dark", f"{color}-oscuro"), ("light", f"{color}-claro")):
            p = PALETAS[n]
            fila = p["cur"] if color == "verde" else mezcla(p["bg"], p["accent"], .12)
            azul = p["fn"] if color == "rojo" else p["kw"]
            txt += (f'\n[theme.custom.{modo}]\npanel_bg = "reset"\nsidebar_bg = "reset"\n'
                    f'active_row_bg = "{fila}"\nselection_bg = "{p["sel"]}"\n'
                    f'accent = "{p["accent"]}"\ntext = "{p["fg"]}"\nred = "{p["err"]}"\ngreen = "{p["green"]}"\n'
                    f'yellow = "{p["str"]}"\nblue = "{azul}"\n')
        (d / f"{color}.toml").write_text(txt, encoding="utf-8")


def main():
    (RAIZ / "themes").mkdir(exist_ok=True)
    for nombre, p in PALETAS.items():
        t = tema(nombre, p)
        out = RAIZ / "themes" / f"patzcode-{nombre}-color-theme.json"
        out.write_text(json.dumps(t, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("escrito", out.name, len(t["colors"]), "colores")
    herdr()
    print("escritos herdr/azul.toml, herdr/rojo.toml, herdr/verde.toml")


if __name__ == "__main__":
    main()
