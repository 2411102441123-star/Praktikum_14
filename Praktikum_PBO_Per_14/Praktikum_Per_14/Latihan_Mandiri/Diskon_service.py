class DiskonCalculator:

    def hitung_diskon(self, harga_awal, persentase_diskon):
        if persentase_diskon < 0:
            return harga_awal
        if persentase_diskon > 100:
            persentase_diskon = 100

        jumlah_diskon = harga_awal * persentase_diskon / 100
        harga_akhir = harga_awal - jumlah_diskon

        # PPN 10% (hanya sekali)
        harga_akhir += harga_akhir * 0.10

        return harga_akhir
