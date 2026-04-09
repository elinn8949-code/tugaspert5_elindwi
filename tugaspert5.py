def buat_matrik(nama, r, c):
  print(f"Input matrik {nama}:")
  return [[int(input(f"{i+1},{j+1}: ")) for j in range(c)]

  def tampil(m):
    print("\nHasil:")
    for i in m:
      print(i)

  while True:
   print(\n1.Tambah 2.Kurang 3.Kali 0.Exit")
   p = int(input("Pilih: "))

  if p == 0:
     print("Selesai")
     break

   r = int(input("Baris: "))
   c = int(input("Kolom: "))

   A = buat_matrik("A", r, c)
   B = buat_matrik("B", r, c)

   if p == 1:
     H = [list(map(lambda x: x[0]+x[1], zip(a, b))) for a, b in zip(A, B)]

   elif p == 2:
     H = [list(map(lambda x: x[0]-x[1], zip (a, b))) for a, b in zip(A, B)

   elif p == 3:
     H = [[sum(x*y for x, y in zip(rA, cB) for cB in zip(*B)] for rA in A]

   else:
     print("Pilihan Salah!")
     continue

   tampil(H)
