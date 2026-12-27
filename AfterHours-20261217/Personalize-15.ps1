$ErrorActionPreference="Stop"
. (Join-Path $PSScriptRoot "studio.ps1")
Set-Location -LiteralPath $PSScriptRoot
python -u src/creator.py --personalize
exit $LASTEXITCODE
