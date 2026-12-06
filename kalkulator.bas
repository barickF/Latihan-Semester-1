DECLARE FUNCTION Hitung# (a AS DOUBLE, b AS DOUBLE, op AS STRING)

Dim bil1 As Double, bil2 As Double
Dim operator As String, ulang As String
Dim hasil As Double

Do
    Cls
    Print "===== KALKULATOR SEDERHANA ====="
    Print
    Input "Bilangan 1             : ", bil1
    Input "Bilangan 2             : ", bil2
    Input "Operator [+, -, *, /]  : ", operator

    If operator = "/" And bil2 = 0 Then
        Print "Hasil                  : Error (pembagian dengan nol)"
    ElseIf operator <> "+" And operator <> "-" And operator <> "*" And operator <> "/" Then
        Print "Hasil                  : Operator tidak valid"
    Else
        hasil = Hitung#(bil1, bil2, operator)
        Print "Hasil                  :"; hasil
    End If

    Print
    Do
        Input "Akan hitung lagi [y/t] : ", ulang
        ulang = LCase$(ulang)
    Loop Until ulang = "y" Or ulang = "t"
Loop While ulang = "y"

Print
Print "Terima kasih!"
End

Function Hitung# (a As Double, b As Double, op As String)
    Select Case op
        Case "+"
            Hitung# = a + b
        Case "-"
            Hitung# = a - b
        Case "*"
            Hitung# = a * b
        Case "/"
            Hitung# = a / b
    End Select
END FUNCTION

