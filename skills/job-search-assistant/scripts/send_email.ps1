param (
    [Parameter(Mandatory=$true)]
    [string]$Subject,

    [Parameter(Mandatory=$true)]
    [string]$BodyFile
)

# Set error action to stop to ensure try/catch catches all errors
$ErrorActionPreference = "Stop"

$configFile = "C:\Users\user\.gemini\antigravity\scratch\email_config.json"

if (-not (Test-Path $configFile)) {
    Write-Error "Config file not found: $configFile"
    exit 1
}

# Read connection details
try {
    $configContent = Get-Content -Raw -Path $configFile
    $config = ConvertFrom-Json $configContent
} catch {
    Write-Error "Error reading or parsing JSON config file: $_"
    exit 1
}

# Check if object parsed successfully
if ($null -eq $config) {
    Write-Error "Parsed config is null."
    exit 1
}

# Validate required fields
$requiredFields = @("smtp_server", "smtp_port", "sender_email", "sender_password", "recipient_email")
foreach ($field in $requiredFields) {
    if (-not $config.PSObject.Properties[$field] -or $null -eq $config.$field -or $config.$field -eq "") {
        Write-Error "Config file is missing required field: $field"
        exit 1
    }
}

# Check for default placeholder values
if ($config.sender_email -eq "YOUR_EMAIL@gmail.com" -or $config.sender_password -eq "YOUR_APP_PASSWORD") {
    Write-Warning "Default email or password detected. Please edit $configFile with your actual credentials."
    exit 1
}

# Check if body file exists
if (-not (Test-Path $BodyFile)) {
    Write-Error "Mail body file not found: $BodyFile"
    exit 1
}

try {
    $bodyText = Get-Content -Raw -Path $BodyFile -Encoding UTF8
} catch {
    Write-Error "Failed to read body file: $_"
    exit 1
}

# Prepare credentials
$secpasswd = ConvertTo-SecureString $config.sender_password -AsPlainText -Force
$mycreds = New-Object System.Management.Automation.PSCredential ($config.sender_email, $secpasswd)

# Send Email
Write-Host "Sending email via $($config.smtp_server):$($config.smtp_port) to $($config.recipient_email) ..."

$mailParams = @{
    From = $config.sender_email
    To = $config.recipient_email
    Subject = $Subject
    Body = $bodyText
    BodyAsHtml = $true
    SmtpServer = $config.smtp_server
    Port = $config.smtp_port
    Credential = $mycreds
    UseSsl = $true
    Encoding = [System.Text.Encoding]::UTF8
}

try {
    Send-MailMessage @mailParams
    Write-Host "Email sent successfully!"
} catch {
    Write-Error "Failed to send email. Details: $_"
    exit 1
}
