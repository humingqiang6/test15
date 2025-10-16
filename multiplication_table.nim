import std/random
import std/strutils

proc printMultiplicationTable() =
  ## Выводит таблицу умножения размером 10x10
  echo "Таблица умножения:"
  echo ""
  
  # Выводим заголовочную строку с числами от 1 до 10
  stdout.write "   |"
  for j in 1..10:
    stdout.write align($j, 4)
  echo ""
  
  # Выводим разделительную линию
  stdout.write "---+"
  for j in 1..10:
    stdout.write "----"
  echo ""
  
  # Выводим строки таблицы
  for i in 1..10:
    stdout.write align($i, 3) & "|"
    for j in 1..10:
      stdout.write align($(i * j), 4)
    echo ""

# Генерируем случайное имя файла
let randomFileName = "multiplication_table_" & $rand(1_000_000) & ".nim"

# Создаем файл с процедурой
var f: File
if open(f, randomFileName, fmWrite):
  f.write """
import std/random
import std/strutils

proc printMultiplicationTable() =
  ## Выводит таблицу умножения размером 10x10
  echo \"Таблица умножения:\"
  echo \"\"
  
  # Выводим заголовочную строку с числами от 1 до 10
  stdout.write \"   |\"
  for j in 1..10:
    stdout.write align(\$j, 4)
  echo \"\"
  
  # Выводим разделительную линию
  stdout.write \"---+\"
  for j in 1..10:
    stdout.write \"----\"
  echo \"\"
  
  # Выводим строки таблицы
  for i in 1..10:
    stdout.write align(\$i, 3) & \"|\"
    for j in 1..10:
      stdout.write align(\$(i * j), 4)
    echo \"\"

# Запускаем процедуру
printMultiplicationTable()
"""
  f.close()
  echo "Файл с таблицей умножения создан: ", randomFileName
else:
  echo "Ошибка при создании файла: ", randomFileName

# Запускаем процедуру в текущем файле
printMultiplicationTable()