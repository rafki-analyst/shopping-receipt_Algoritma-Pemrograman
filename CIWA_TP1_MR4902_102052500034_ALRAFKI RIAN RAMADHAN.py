# input nama pelanggan
nama_pelanggan=input("Nama Pelanggan : ")

# daftar makanan & minuman
print("="*10,"WAROENG KITA","="*10)
print("="*4,"DAFTAR MAKANAN & MINUMAN","="*4)

# buat variabel
ngs = "Nasi Goreng Spesial"
hngs = 20000 
mb = "Mie Bangladesh"
hmb = 17000
ag = "Ayam Geprek"
hag = 15000
etm = "Es Teh Manis"
hetm = 5000
am = "Air Mineral"
ham = 3000

# print daftar
print(f"1.{ngs}  : Rp {hngs:,}") # {:,} untuk memberi pemisah ribuan dengan "," (standar internasional). 
print(f"2.{mb}       : Rp {hmb:,}")
print(f"3.{ag}          : Rp {hag:,}")
print(f"4.{etm}         : Rp {hetm:,}")
print(f"5.{am}          : Rp {ham:,}")

#input pesanan
print("="*12,"PESANAN","="*12)

#variabel setiap pesanan
qngs = int(input(f"Jumlah {ngs} : "))
qmb = int(input(f"Jumlah {mb}      : "))
qag = int(input(f"Jumlah {ag}         : "))
qetm = int(input(f"Jumlah {etm}        : "))
qam = int(input(f"Jumlah {am}         : "))

print("="*8,"STRUK PEMBAYARAN","="*8) # struk pembayaran
print(f"Nama Pelanggan : {nama_pelanggan}")

import datetime #import library datetime
x = datetime.datetime.now() #membuat variabel untuk menamoung tanggal
date = x.strftime("%Y-%m-%d %H:%M:%S") #sortir y(year) m(month) d(day) h(hour) m(minute) s(second)
print(f"Tanggal : {date}") 

# quatity pesanan
print("-"*34)
print(f"{ngs} {qngs} x Rp {hngs:,}")
print(f"{mb}      {qmb} x Rp {hmb:,}")
print(f"{ag}         {qag} x Rp {hag:,}")
print(f"{etm}        {qetm} x Rp {hetm:,}")
print(f"{am}         {qam} x Rp {ham:,}")
print("-"*34)

# harga awal
sum_pembelian = ((qngs*hngs)+(qmb*hmb)+(qag*hag)+(qetm*hetm)+(qam*ham))

# diskon(5%)
ds=0.05 #diskon(%) bisa dubah dengan mengganti di nilai ds
dis=sum_pembelian*ds

# pajak(11%)
pj=0.11 #pajak(%) bisa dubah dengan mengganti di nilai pj
pjk=dis*pj

# display harga
print(f"Total Harga : Rp{sum_pembelian:,.2f}") # (:,.2f) untuk mengatur jumlah angka desimal dan pemisah ribuan
print(f"Diskon (5%) : ( - Rp{dis:,.2f})") 
print(f"Pajak (11%) : ( + Rp{pjk:,.2f})")
print("-"*34)

# harga akhir
harga_akhir = sum_pembelian-dis+pjk
print(f"TOTAL BAYAR : Rp{harga_akhir:,.2f}")
print("="*34)
print("Terimakasih Telah Berkunjung!")