class AkunBank:
  def __init__(self, nomor, pemilik, saldo_awal):
     self.nomor = nomor 
     self.pemilik = pemilik
     self.saldo = saldo_awal
     self.riwayat = []
  
  def cek_saldo(self):
    print(f"Saldo {self.pemilik}: Rp{self.saldo}")
    
  def tarik_tunai(self, jumlah):
    if jumlah > 0:
      if jumlah <= self.saldo:
        self.saldo -= jumlah
        self.riwayat.append(f"{self.pemilik} menarik Rp{jumlah}")
      else:
        print(f"Saldo milik {self.pemilik} tidak cukup!")
    else:
      print("Jumlah harus lebih dari 0!")
  
  def transfer(self, tujuan, jumlah):
    biaya_admin = 2500
    if jumlah > 0:
      total_potong = jumlah + biaya_admin
      if self.saldo >= total_potong:
        self.saldo -= total_potong
        tujuan.saldo += jumlah
        self.riwayat.append(f"Transfer Rp{jumlah} ke {tujuan.pemilik} Berhasil! (Biaya admin :{biaya_admin})")
      else:
        print("Transfer Gagal: Saldo tidak cukup.")
    else:
      print("Jumlah harus lebih dari 0!")

  def riwayat_transaksi(self):
    print(f"===RIWAYAT TRANSAKSI-{self.pemilik}===")
    for riwayat_pesan in self.riwayat:
      print(f"{riwayat_pesan}")

    