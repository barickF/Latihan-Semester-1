' ====================================================================
' PROGRAM PERHITUNGAN ONGKOS KIRIM EKSPEDISI
' ====================================================================

DECLARE FUNCTION HitungTarifBerat# (berat AS SINGLE)
DECLARE FUNCTION HitungBiayaJarak# (jarak AS SINGLE)
DECLARE FUNCTION HitungBiayaExpress# (layanan AS STRING, tarifDasar AS DOUBLE)

Cls
Dim NamaPelanggan As String
Dim BeratPaket As Single
Dim Jarak As Single
Dim JenisLayanan As String

Dim TarifDasar As Double
Dim BiayaJarak As Double
Dim BiayaExpress As Double
Dim TotalOngkir As Double

' --- 1. INPUT DATA DI PROGRAM UTAMA ---
Print "=== SISTEM PERHITUNGAN ONGKOS KIRIM ==="
Input "Masukkan Nama Pelanggan       : ", NamaPelanggan
Input "Masukkan Berat Paket (kg)     : ", BeratPaket
Input "Masukkan Jarak Pengiriman (km): ", Jarak
Input "Jenis Layanan (Reguler/Express): ", JenisLayanan

' --- 2, 3, 4. PEMANGGILAN SUBPROGRAM DENGAN PARAMETER ---
TarifDasar = HitungTarifBerat#(BeratPaket)
BiayaJarak = HitungBiayaJarak#(Jarak)
BiayaExpress = HitungBiayaExpress#(JenisLayanan, TarifDasar)

' --- 5. HITUNG TOTAL ONGKOS KIRIM ---
TotalOngkir = TarifDasar + BiayaJarak + BiayaExpress

' --- 6. TAMPILKAN HASIL ---
Print
Print "======================================="
Print "          RINCIAN PENGIRIMAN           "
Print "======================================="
Print "Nama Pelanggan   : "; NamaPelanggan
Print "Berat Paket      : "; BeratPaket; "kg"
Print "Jarak Pengiriman : "; Jarak; "km"
Print "Jenis Layanan    : "; UCase$(JenisLayanan)
Print "---------------------------------------"
Print "Tarif Dasar Berat: Rp"; TarifDasar
Print "Biaya Jarak      : Rp"; BiayaJarak
Print "Biaya Express    : Rp"; BiayaExpress
Print "---------------------------------------"
Print "TOTAL ONGKOS KIRIM : Rp"; TotalOngkir
Print "======================================="
End

' ====================================================================
' SUBPROGRAM 1: MENENTUKAN TARIF DASAR BERDASARKAN BERAT
' ====================================================================
Function HitungTarifBerat# (berat As Single)
    If berat <= 2 Then
        HitungTarifBerat# = 10000
    ElseIf berat > 2 And berat <= 5 Then
        HitungTarifBerat# = 15000
    ElseIf berat > 5 And berat <= 10 Then
        HitungTarifBerat# = 25000
    Else
        HitungTarifBerat# = 40000
    End If
End Function

' ====================================================================
' SUBPROGRAM 2: MENENTUKAN BIAYA TAMBAHAN BERDASARKAN JARAK
' ====================================================================
Function HitungBiayaJarak# (jarak As Single)
    If jarak <= 10 Then
        HitungBiayaJarak# = 5000
    ElseIf jarak > 10 And jarak <= 50 Then
        HitungBiayaJarak# = 10000
    ElseIf jarak > 50 And jarak <= 100 Then
        HitungBiayaJarak# = 20000
    Else
        HitungBiayaJarak# = 35000
    End If
End Function

' ====================================================================
' SUBPROGRAM 3: MENGHITUNG BIAYA TAMBAHAN LAYANAN EXPRESS
' ====================================================================
Function HitungBiayaExpress# (layanan As String, tarifDasar As Double)
    If UCase$(layanan) = "EXPRESS" Then
        HitungBiayaExpress# = tarifDasar * 0.5
    Else
        HitungBiayaExpress# = 0
    End If
End Function

