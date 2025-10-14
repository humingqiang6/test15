# PowerShell script to get a list of processes and save to a file with a random name

# Generate a random filename
$randomFileName = [System.IO.Path]::GetRandomFileName() + ".txt"

# Get the list of processes and save to the file
Get-Process | Out-File -FilePath $randomFileName

Write-Host "Список процессов сохранен в файл: $randomFileName"