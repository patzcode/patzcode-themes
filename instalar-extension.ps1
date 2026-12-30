# Instala (o actualiza) PatzCode Themes en VS Code, en Windows.
#
#   irm https://raw.githubusercontent.com/patzcode/patzcode-themes/main/instalar-extension.ps1 | iex
#
# Baja el .vsix de la última versión publicada en GitHub y se lo pasa al editor. No pide permisos de administrador ni
# cambia nada más. $env:PATZCODE_THEMES_VSIX = '<ruta a un .vsix>' instala ese archivo en vez de bajarlo (para probar).
& {
  $ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
  $repo = 'patzcode/patzcode-themes'
  $editor = 'code', 'code-insiders', 'codium', 'cursor' | ForEach-Object { Get-Command $_ -ErrorAction SilentlyContinue } | Select-Object -First 1 -ExpandProperty Source
  if (-not $editor) {
    $editor = "$env:LOCALAPPDATA\Programs\Microsoft VS Code\bin\code.cmd", "$env:ProgramFiles\Microsoft VS Code\bin\code.cmd" | Where-Object { Test-Path $_ } | Select-Object -First 1
  }
  if (-not $editor) { throw 'PatzCode Themes: no encuentro VS Code. Instala VS Code y vuelve a intentarlo.' }
  if ($env:PATZCODE_THEMES_VSIX) {
    if (-not (Test-Path $env:PATZCODE_THEMES_VSIX)) { throw "PatzCode Themes: no existe $env:PATZCODE_THEMES_VSIX." }
    Write-Host "PatzCode Themes (archivo local) -> $editor"
    & $editor --install-extension $env:PATZCODE_THEMES_VSIX --force
    if ($LASTEXITCODE) { throw 'PatzCode Themes: el editor no pudo instalarlo.' }
  } else {
    $version = (Invoke-RestMethod "https://api.github.com/repos/$repo/releases/latest").tag_name
    if ($version -notmatch '^v\d+\.\d+\.\d+$') { throw "PatzCode Themes: no reconozco la version '$version'." }
    $vsix = Join-Path ([IO.Path]::GetTempPath()) "patzcode-themes-$($version.Substring(1)).vsix"
    Write-Host "PatzCode Themes $version -> $editor"
    try {
      Invoke-WebRequest "https://github.com/$repo/releases/download/$version/patzcode-themes-$($version.Substring(1)).vsix" -OutFile $vsix -UseBasicParsing
      & $editor --install-extension $vsix --force
      if ($LASTEXITCODE) { throw 'PatzCode Themes: el editor no pudo instalarlo.' }
    } finally { Remove-Item $vsix -ErrorAction SilentlyContinue }
  }
  Write-Host 'Listo. Elige el tema con Ctrl+K Ctrl+T -> PatzCode Azul, Rojo o Verde.'
}
