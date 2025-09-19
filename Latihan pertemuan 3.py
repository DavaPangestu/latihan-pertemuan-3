###### awalan !!!!!!!!

aList= ["dava", 27, "Gaotacihuy", True]
print (aList)


######### phase kedua !!!!!!

from datetime import date
tgl_v1 = date.today()
print(tgl_v1)

import datetime as vDate
tanggal = vDate.date.today()
print(tanggal)

mahasiswa =["dava", "2020203123","Informatika", "DAA", f"{tanggal.day}-{tanggal.month}-{tanggal.year}","Universitas Pembangunan Jaya"]
print(mahasiswa)

######### pahse ketiga !!!!!!!!!!!!!!

print("NIM ", mahasiswa[1:2])
#prodi 
print("prodi ", mahasiswa[2:3])
#nim dan prodi
print("NIM & Prodi", mahasiswa[1:3])


print("nama kampus ", mahasiswa[5:6])

mahasiswa = ["dava","2020203123", "Prodi Informatika","DAA", str(tanggal), "Universitas Pembangunan Jaya"]
mahasiswa = ["UPJ "] + mahasiswa
print(mahasiswa)

########## phase keempat !!!!!!!!!





# Membuat tuple bersarang
nested_tuple = (100, (200, 400, 600), 300, (400, 800))

# Menampilkan isi tuple
print(nested_tuple)

# Membuat tuple UPJ
UPJ = ("Universitas", "Pembangunan", "Jaya")
print(UPJ)





# dictionary dengan key-value
data_mahasiswa = {
    "Nama": "Dava Pangestu",   
    "NIM": "2023071029",            
    "Prodi": "Informatika",
    "Universitas": "UPJ"
}
print(data_mahasiswa)




#
yellow = {"dandelions", "fire hydrant", "leaves"}
red = {"rose", "blood", "fire hydrant", "leaves"}

print(yellow | red)  
print(yellow & red) #######<<<<<<<<<< ini bedanya cuman dibagian logo tengah




import pandas as pd 

# Membuat DataFrame
mahasiswa = pd.DataFrame({
    "No": [1, 2, 3],
    "Prodi": ["Informatika", "Sistem Informasi", "Teknik Sipil"],
    "Mahasiswa": [50, 55, 40],
    "Lakilaki": [30, 30, 30],
    "Perempuan": [20, 25, 10]
})

print(mahasiswa)


###latihan matrixxx mashih data frame

import numpy as np

# Membuat matrix
matrix = np.array([
    [100, 200, 300],
    [700, 600, 500],
    [900, 1000, 800]
])

print("Matrix Asli:")
print(matrix)


transpose_matrix = matrix.T

print("\nMatrix Transpose:")
print(transpose_matrix)
