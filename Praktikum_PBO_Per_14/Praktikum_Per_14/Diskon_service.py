

class DiskonCalculator:
    def hitung_diskon(self, harga_awal, persentase_diskon):
        jumlah_diskon =harga_awal * persentase_diskon / 100
        harga_akhir = harga_awal - jumlah_diskon
        return harga_akhir


if __name__ == "__main__":
    calc = DiskonCalculator()
    hasil = calc.hitung_diskon(1000.0, 10)
    print("Hasil:", hasil)

