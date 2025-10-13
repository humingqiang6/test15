Sub FormatExcelSheet()
    '
    ' FormatExcelSheet Macro
    ' Formats the active Excel sheet with a title, headers, and basic styling.
    '

    ' Set the title in cell A1 and merge cells A1 to D1
    Range("A1:D1").Select
    With Selection
        .Merge
        .HorizontalAlignment = xlCenter
        .VerticalAlignment = xlBottom
        .WrapText = False
        .Orientation = 0
        .AddIndent = False
        .IndentLevel = 0
        .ShrinkToFit = False
        .ReadingOrder = xlContext
        .MergeCells = True
    End With
    Range("A1").Select
    ActiveCell.FormulaR1C1 = "Sales Report"
    With Selection.Font
        .Name = "Calibri"
        .Size = 18
        .ColorIndex = xlAutomatic
        .Bold = True
    End With
    
    ' Add headers to row 2
    Range("A2").Select
    ActiveCell.FormulaR1C1 = "Product"
    Range("B2").Select
    ActiveCell.FormulaR1C1 = "Q1"
    Range("C2").Select
    ActiveCell.FormulaR1C1 = "Q2"
    Range("D2").Select
    ActiveCell.FormulaR1C1 = "Total"
    
    ' Format the header row (row 2)
    Range("A2:D2").Select
    Selection.Font.Bold = True
    With Selection.Interior
        .Pattern = xlSolid
        .PatternColorIndex = xlAutomatic
        .Color = 12632256 ' Light grey
        .TintAndShade = 0
        .PatternTintAndShade = 0
    End With
    
    ' Auto-fit the columns
    Columns("A:D").Select
    Selection.Columns.AutoFit

    ' Format the title cell A1
    Range("A1").Select
    With Selection.Borders(xlEdgeBottom)
        .LineStyle = xlContinuous
        .Weight = xlThin
        .ColorIndex = xlAutomatic
    End With

End Sub