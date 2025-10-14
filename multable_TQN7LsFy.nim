proc printMultiplicationTable() =
  for i in 1..9:
    for j in 1..i:
      stdout.write($j & " * " & $i & " = " & $(i*j) & "\t")
    stdout.write("\n")

printMultiplicationTable()