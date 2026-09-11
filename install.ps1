# AntiGravity Skills One-Click Installer for Windows
# Usage: irm https://raw.githubusercontent.com/kymco2000/antigravity-skills/main/install.ps1 | iex

$ErrorActionPreference = "Stop"

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "   🚀 AntiGravity 全套技能包 (Skills) 一鍵安裝器   " -ForegroundColor Green
Write-Host "==================================================" -ForegroundColor Cyan

$targetDir = "$env:USERPROFILE\.gemini\config\skills"
if (!(Test-Path $targetDir)) {
    Write-Host "[1/3] 建立目標目錄: $targetDir" -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
} else {
    Write-Host "[1/3] 目標目錄已存在: $targetDir" -ForegroundColor Yellow
}

$tempZip = "$env:TEMP\antigravity-skills.zip"
$tempExtract = "$env:TEMP\antigravity-skills-main"

Write-Host "[2/3] 正在下載最新技能包..." -ForegroundColor Yellow
$downloadUrl = "https://github.com/kymco2000/antigravity-skills/archive/refs/heads/main.zip"
Invoke-WebRequest -Uri $downloadUrl -OutFile $tempZip -UseBasicParsing

if (Test-Path $tempExtract) {
    Remove-Item -Recurse -Force $tempExtract
}

Write-Host "[3/3] 正在解壓縮並安裝技能..." -ForegroundColor Yellow
Expand-Archive -Path $tempZip -DestinationPath $env:TEMP -Force

$sourceSkills = "$env:TEMP\antigravity-skills-main\skills\*"
Copy-Item -Path $sourceSkills -Destination $targetDir -Recurse -Force

# 清理暫存檔
Remove-Item -Force $tempZip -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "$env:TEMP\antigravity-skills-main" -ErrorAction SilentlyContinue

$installedCount = (Get-ChildItem -Path $targetDir -Directory).Count

Write-Host "==================================================" -ForegroundColor Green
Write-Host "  🎉 安裝成功！共已安裝 $installedCount 個技能模組。" -ForegroundColor Green
Write-Host "  ✨ 請重新啟動 AntiGravity 或開啟新對話即可生效！" -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Green