Attribute VB_Name = "format_excel_macro"
Sub FormatExcelSheet()
    '
    ' FormatExcelSheet Macro
    ' This macro formats the active Excel sheet by setting column widths, row heights, and applying basic styles.
    '

    ' Set column widths
    Columns("A:A").ColumnWidth = 15
    Columns("B:B").ColumnWidth = 20
    Columns("C:C").ColumnWidth = 25
    
    ' Set row heights for the first few rows
    Rows("1:1").RowHeight = 25
    Rows("2:2").RowHeight = 20
    
    ' Format the header row (Row 1)
    With Rows("1:1")
        .Font.Bold = True
        .Interior.Color = RGB(79, 129, 189) ' Blue background
        .Font.Color = RGB(255, 255, 255)     ' White font
        .HorizontalAlignment = xlCenter
    End With
    
    ' Auto-fit the rest of the columns
    Columns.AutoFit
    
    ' Add borders to the used range
    With ActiveSheet.UsedRange.Borders
        .LineStyle = xlContinuous
        .Weight = xlThin
        .ColorIndex = xlAutomatic
    End With
    
    MsgBox "Excel sheet formatting completed!", vbInformation, "Macro Complete"
    
End Sub