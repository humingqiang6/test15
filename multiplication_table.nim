proc printMultiplicationTable() =
  ## Выводит таблицу умножения размером 10x10.
  for i in 1..10:
    for j in 1..10:
      let product = $ (i * j)
      # Вычисляем количество пробелов для выравнивания (макс. длина числа 3 символа: 10*10=100 -> 3 символа + 1 пробел)
      let padding = 4 - product.len
      for k in 1..padding:
        stdout.write(" ")
      stdout.write(product)
    echo()

# Вызов процедуры
printMultiplicationTable()