import pandas as pd
import matplotlib.pyplot as plt

#Import file Excel
file_path = "data_mahasiswa.xlsx"
data = pd.read_excel(r"D:\New Stuff\Python\excel python\data_mahasiswa.xlsx",engine="openpyxl")

#Hitung rata-rata untuk setiap mahasiswa
data['Rata-rata'] = (data['Nilai Tugas']*0.3)+(data['Nilai UTS']*0.3)+(data['Nilai UAS']*0.4) 
data['Status'] = data['Rata-rata'].apply(lambda x: 'Lulus' if x>= 75 else 'Tidak Lulus')
data['Rata-rata'] = ((data['Rata-rata'] + 0.9999).astype(int)).astype(float)

#Cari mahasiswa dengan nilai rata-rata tertinggi
data=data.sort_values(by='Rata-rata',ascending=False)
nilai_tertinggi = data['Rata-rata'].max()
top5=data.head(5)

#Tampilkan hasil di console
print("=== Data Mahasiswa dengan Nilai Rata-rata ===")
print(data)
print("\n=== Mahasiswa dengan Nilai Tertinggi ===")
print(top5[['NIM', 'Nama Mahasiswa', 'Rata-rata', 'Status']])

#tampilkan grafik
plt.figureflgsize=((10,6))
colors=['green' if status=='Lulus' else 'red' for status in data['Status']]
bars = plt.bar(data['Nama Mahasiswa'],data['Rata-rata'],color=colors)
plt.title('Perbandingan Nilai Rata-rata Mahasiswa', fontsize=14, fontweight='bold')
plt.xlabel('Nama Mahasiswa')
plt.ylabel('Nilai Rata-rata')
plt.xticks(rotation=45, ha='right')
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
        f"{bar.get_height():.2f}", ha='center', fontsize=9)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

#Simpan ke file Excel baru
output_file = r"D:\New Stuff\Python\excel python\data_mahasiswa_revisi.xlsx"
data.to_excel(output_file, index=False)

print(f"\nFile hasil telah disimpan ke: {output_file}")

#pesan baru