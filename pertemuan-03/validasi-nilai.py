nilai = float(input("Masukan nilai (0-100): "))

while nilai < 0 or nilai > 100:
    print("Nilai tidak valid, silahkan ulangi.")
    nilai = float(input("Masukan nilai (0-100): "))

print(f"Nilai diterima: {nilai:.2f}")