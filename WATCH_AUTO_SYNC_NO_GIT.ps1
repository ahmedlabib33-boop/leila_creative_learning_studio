$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

if (-not $env:GITHUB_REPO) { $env:GITHUB_REPO = "ahmedlabib33-boop/leila_creative_learning_studio" }
if (-not $env:GITHUB_BRANCH) { $env:GITHUB_BRANCH = "main" }
if (-not $env:GITHUB_SYNC_INTERVAL) { $env:GITHUB_SYNC_INTERVAL = "30" }

if (-not $env:GITHUB_TOKEN) {
    $secure = Read-Host "Paste GitHub token with repository contents permission" -AsSecureString
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try {
        $env:GITHUB_TOKEN = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr)
    }
    finally {
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    }
}

Write-Host "No-Git auto-sync is running."
Write-Host "Repository: $env:GITHUB_REPO"
Write-Host "Branch: $env:GITHUB_BRANCH"
Write-Host "Interval: $env:GITHUB_SYNC_INTERVAL seconds"
Write-Host "Press Ctrl+C to stop."

python scripts\github_api_sync.py --repo $env:GITHUB_REPO --branch $env:GITHUB_BRANCH --watch --interval ([int]$env:GITHUB_SYNC_INTERVAL)
