import pandas as pd

file_path = r"DataWisudawan.xlsx"
data = pd.read_excel(r"D:\New Stuff\Python\excel python\DataWisudawan.xlsx",engine="openpyxl")

data = data.dropna(subset=['NIM'])
data = data.drop_duplicates(subset=['NIM'],keep='first')

data = data.dropna(subset=['Nama Mahasiswa'])
data = data.drop_duplicates(subset=['Nama Mahasiswa'],keep='first')

data = data.dropna(subset=['Program Studi'])

data = data.dropna(subset=['IPK'])

data = data[~(
    ((data['Program Studi'].str.upper().str.contains('D4')) & (data['Lama Studi (Semester)'] > 10)) |
    ((data['Program Studi'].str.upper().str.contains('D3')) & (data['Lama Studi (Semester)'] > 8))
)]

data = data[(data['IPK'] > 0) & (data['IPK'] <= 4)]

text_cols = ['Nama Mahasiswa']

for col in text_cols:
    if col in data.columns:
        data[col] = data[col].astype(str).str.strip().str.title()

if 'Program Studi' in data.columns:
    data['Program Studi'] = data['Program Studi'].astype(str).str.strip().str.upper()

data.to_excel("data_mahasiswa_bersih.xlsx", index=False)

print("✅ Data mahasiswa bersih berhasil disimpan ke 'data_mahasiswa_bersih.xlsx'")