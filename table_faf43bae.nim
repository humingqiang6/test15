# Процедура для вывода таблицы умножения
import strutils

proc printMultiplicationTable(size: int = 10) =
  ## Выводит таблицу умножения размером size x size
  
  # Выводим заголовок
  stdout.write("    ")
  for i in 1..size:
    stdout.write($i & "   ")
  stdout.write("\n")
  
  # Выводим разделитель
  stdout.write("    ")
  for i in 1..size:
    stdout.write("----")
  stdout.write("\n")
  
  # Выводим строки таблицы
  for i in 1..size:
    stdout.write($i & " | ")
    for j in 1..size:
      stdout.write($(i * j) & "   ")
    stdout.write("\n")

# Пример использования
printMultiplicationTable(10)