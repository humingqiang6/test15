# Получаем список процессов
$processes = Get-Process

# Генерируем случайное имя файла с расширением .txt
$randomFileName = [System.IO.Path]::GetRandomFileName() + ".txt"

# Сохраняем список процессов в файл
$processes | Out-File -FilePath $randomFileName -Encoding UTF8

Write-Host "Список процессов сохранен в файл: $randomFileName"