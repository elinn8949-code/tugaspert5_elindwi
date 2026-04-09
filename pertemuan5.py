mahasiswa = {
  "10121001": "Asep",
  "10121002": "Budi",
  "10121003": "Cecep"
}

nilai = {
 "10121001":[50, 70, 40, 80],
 "10121002":[78, 78, 80, 65],
 "10121003":[57, 68, 67, 69]
}

rata = {k: sum(v)/len(v) for k, v in nilai.items()}
terbaik = max(rata.items(), key=lambda x: x[1])

print("Mahasiswa Terpintar:")
print("Nim :", terbaik[0])
print(Nama :", mahasiswa[terbaik[0]])
print("Nilai:", round(terbaik[1], 2))

rata_mk = list(map(lambda x: sum(x)/len(x), zip(*nilai.values())))
terkecil = min(enumerate(rata_mk, 1), key=lambda x: x[1])

print("\nMata kuliah Nilai Terkecil:")
print("MK", terkecil[0])
print("Nilai:", round(terkecil[1], 2))
