#!/usr/bin/env python3
"""Arma patzcode-themes-<versión>.vsix sin instalar vsce: un .vsix es un zip con un manifiesto y la carpeta extension/."""
import json, os, zipfile
from xml.sax.saxutils import escape

here = os.path.dirname(os.path.abspath(__file__))
pkg = json.load(open(os.path.join(here, "package.json"), encoding="utf-8"))
# Lo mismo que deja pasar .vscodeignore
files = ["package.json", "README.md", "CHANGELOG.md", "LICENSE", pkg["icon"]] + \
        sorted("themes/" + f for f in os.listdir(os.path.join(here, "themes")) if f.endswith("-color-theme.json"))
out = os.path.join(here, f"{pkg['name']}-{pkg['version']}.vsix")
repo = pkg["repository"]["url"].removesuffix(".git")

manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{pkg['name']}" Version="{pkg['version']}" Publisher="{pkg['publisher']}"/>
    <DisplayName>{escape(pkg['displayName'])}</DisplayName>
    <Description xml:space="preserve">{escape(pkg['description'])}</Description>
    <Tags>{escape(",".join(pkg.get("keywords", [])))}</Tags>
    <Categories>{",".join(pkg["categories"])}</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{pkg['engines']['vscode']}"/>
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui,workspace"/>
      <Property Id="Microsoft.VisualStudio.Services.Links.Source" Value="{repo}"/>
      <Property Id="Microsoft.VisualStudio.Services.Branding.Color" Value="{pkg['galleryBanner']['color']}"/>
      <Property Id="Microsoft.VisualStudio.Services.Branding.Theme" Value="{pkg['galleryBanner']['theme']}"/>
    </Properties>
    <License>extension/LICENSE</License>
    <Icon>extension/{pkg['icon']}</Icon>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Dependencies/>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.Changelog" Path="extension/CHANGELOG.md" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/{pkg['icon']}" Addressable="true"/>
  </Assets>
</PackageManifest>
"""
types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension=".json" ContentType="application/json"/><Default Extension=".md" ContentType="text/markdown"/>
<Default Extension=".png" ContentType="image/png"/><Default Extension="" ContentType="text/plain"/><Default Extension=".vsixmanifest" ContentType="text/xml"/>
</Types>
"""
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("extension.vsixmanifest", manifest)
    z.writestr("[Content_Types].xml", types)
    for f in files: z.write(os.path.join(here, f), "extension/" + f)
print(out)
