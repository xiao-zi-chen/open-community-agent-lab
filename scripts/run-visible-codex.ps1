param(
    [Parameter(Mandatory = $true)]
    [string]$PromptFile,
    [string]$OutputFile = "artifacts/codex-output.md",
    [double]$MemoryFloorGB = 1.0,
    [double]$WindowHoldSeconds = 15
)

$ErrorActionPreference = "Stop"
$os = Get-CimInstance Win32_OperatingSystem
$freeGB = [math]::Round($os.FreePhysicalMemory / 1MB, 2)
if ($freeGB -lt $MemoryFloorGB) {
    throw "STOP available memory is $freeGB GB, below the $MemoryFloorGB GB floor"
}

$codex = Get-Command codex -ErrorAction Stop
$promptPath = (Resolve-Path -LiteralPath $PromptFile).Path
$outputPath = [IO.Path]::GetFullPath($OutputFile)
$outputDir = Split-Path -Parent $outputPath
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null

$escapedPrompt = $promptPath.Replace("'", "''")
$escapedOutput = $outputPath.Replace("'", "''")
$escapedCodex = $codex.Source.Replace("'", "''")
$hold = [math]::Max(0, $WindowHoldSeconds)
$inner = @"
`$ErrorActionPreference = 'Stop'
Get-Content -Raw -LiteralPath '$escapedPrompt' | & '$escapedCodex' exec --search --ask-for-approval never -m gpt-6.3-astra -c model_reasoning_effort=max -c service_tier=fast --sandbox read-only -o '$escapedOutput' -
`$code = `$LASTEXITCODE
Write-Host "Codex finished with exit=`$code"
Start-Sleep -Seconds $hold
exit `$code
"@

Start-Process -FilePath "powershell.exe" -WindowStyle Normal -ArgumentList @(
    "-NoProfile",
    "-ExecutionPolicy", "Bypass",
    "-Command", $inner
)
Write-Host "Started visible Codex PowerShell. Available memory was $freeGB GB."

