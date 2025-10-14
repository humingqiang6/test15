# PowerShell script to get current user information
Write-Host "Getting current user information..."
$currentUser = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$currentUser.Name
$currentUser.User
$currentUser.Groups | ForEach-Object { $_.Translate([System.Security.Principal.NTAccount]) }