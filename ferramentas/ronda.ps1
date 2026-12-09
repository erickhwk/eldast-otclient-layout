# Captura a janela do cliente de teste a cada 1,5 s e descarta as capturas em branco.
# Uso: powershell -File ronda.ps1 -Pasta C:\caminho\ronda -Segundos 480
# Enquanto roda, a pessoa navega pelas telas (5 s em cada); depois escolha os quadros.
param([string]$Pasta = "$PSScriptRoot\ronda", [int]$Segundos = 420)
New-Item -ItemType Directory -Force $Pasta | Out-Null
$cap = Join-Path $PSScriptRoot 'captura.ps1'
$fim = (Get-Date).AddSeconds($Segundos)
$i = 0
while ((Get-Date) -lt $fim) {
  $i++
  $f = Join-Path $Pasta ('r{0:D4}.png' -f $i)
  & $cap -Saida $f | Out-Null
  if ((Test-Path $f) -and (Get-Item $f).Length -lt 200000) { Remove-Item $f }
  Start-Sleep -Milliseconds 1500
}
