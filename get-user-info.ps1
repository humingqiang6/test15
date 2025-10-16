# PowerShell脚本：获取当前用户信息并保存到随机命名的.ps1文件中

# 获取当前用户信息
$currentUserInfo = @{
    UserName = $env:USERNAME
    UserDomain = $env:USERDOMAIN
    ComputerName = $env:COMPUTERNAME
    UserSID = (Get-CimInstance Win32_UserAccount -Filter "Name='$env:USERNAME'").SID
    HomeDirectory = $env:USERPROFILE
    LogonServer = $env:LOGONSERVER
    OSVersion = (Get-CimInstance Win32_OperatingSystem).Version
    LastBootTime = (Get-CimInstance Win32_OperatingSystem).LastBootUpTime
}

# 创建包含用户信息的脚本内容
$scriptContent = @"
# Generated PowerShell script with user information
# Created on: $(Get-Date)

`$userInfo = @{
    UserName = '$($currentUserInfo.UserName)'
    UserDomain = '$($currentUserInfo.UserDomain)'
    ComputerName = '$($currentUserInfo.ComputerName)'
    UserSID = '$($currentUserInfo.UserSID)'
    HomeDirectory = '$($currentUserInfo.HomeDirectory)'
    LogonServer = '$($currentUserInfo.LogonServer)'
    OSVersion = '$($currentUserInfo.OSVersion)'
    LastBootTime = '$($currentUserInfo.LastBootTime)'
}

Write-Host "Current User Information:"
foreach (`$key in `$userInfo.Keys) {
    Write-Host "`$key : `$(`$userInfo[`$key])"
}

# Return the user info object
return `$userInfo
"@

# 生成随机文件名
$randomFileName = "UserInfo_" + (Get-Random -Maximum 99999) + ".ps1"

# 将内容写入随机命名的.ps1文件
$scriptContent | Out-File -FilePath $randomFileName -Encoding UTF8

Write-Host "User information has been saved to: $randomFileName"
Write-Host "File location: $(Get-Location)\$randomFileName"