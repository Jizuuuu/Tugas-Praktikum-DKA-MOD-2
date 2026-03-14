import numpy as np   # mengimpor library numpy agar bisa menggunakan array dan fungsi statistik

data = []   # membuat list kosong untuk menyimpan data mahasiswa sementara

n = int(input("Jumlah mahasiswa: "))   # meminta jumlah mahasiswa yang akan diinput

for i in range(n):   # melakukan perulangan sesuai jumlah mahasiswa
    nama = input("Nama: ")   
    nim = input("NIM: ")   
    nilai = float(input("Nilai: ")) 
    tahun = int(input("Tahun masuk: "))  
    
    data.append([nama, nim, nilai, tahun])   # menyimpan data mahasiswa ke dalam list data

mhs = np.array(data, dtype=object)   # mengubah list data menjadi numpy array

print("\nData mahasiswa:")   
for i in mhs:   # perulangan untuk menampilkan setiap data mahasiswa
    print(i)

nilai = np.array(mhs[:,2], dtype=float)   # mengambil kolom nilai (index ke-2) dari array mahasiswa

print("Nilai tertinggi:", np.max(nilai))  
print("Nilai terendah:", np.min(nilai))   
print("Nilai rata-rata:", np.mean(nilai))   

cari = input("\nCari nama / NIM: ")   

for i in mhs:   # melakukan pencarian pada setiap data mahasiswa
    if cari == i[0] or cari == i[1]:   # jika input sama dengan nama atau NIM
        print("Data:", i)   