import numpy as np   # mengimpor library numpy agar bisa menggunakan array

data = [] 

n = int(input("Jumlah barang: "))   

for i in range(n):   # perulangan untuk memasukkan data barang sesuai jumlah
    nama = input("Nama barang: ")   
    kode = input("Kode barang: ") 
    jumlah = int(input("Jumlah: "))  
    harga = float(input("Harga per unit: "))  
    
    data.append([nama, kode, jumlah, harga])   # menyimpan data barang ke dalam list

barang = np.array(data, dtype=object)   # mengubah list data menjadi numpy array

print("\nData inventaris:")
for i in barang:   # perulangan untuk menampilkan semua data barang
    print(i)

total = 0   # membuat variabel total untuk menyimpan total nilai inventaris
for i in barang:   # perulangan untuk menghitung total nilai inventaris
    total = total + (i[2] * i[3])   # jumlah barang dikali harga per unit

print("Total nilai inventaris:", total)  

cari = input("\nCari nama barang / kode barang: ")  

for i in barang:   # perulangan untuk mencari barang dalam array
    if cari == i[0] or cari == i[1]:   # jika input sama dengan nama atau kode barang
        print("Data:", i)   # menampilkan data barang yang ditemukan