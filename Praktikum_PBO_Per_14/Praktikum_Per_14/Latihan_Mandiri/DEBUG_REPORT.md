# DEBUG REPORT – Bug PPN 10%

## Deskripsi Bug
Hasil perhitungan harga akhir lebih besar dari yang seharusnya.
Diduga PPN 10% dihitung lebih dari satu kali.

## Langkah Debug Menggunakan pdb
1. Jalankan program dengan:
   python -m pdb diskon.py

2. Pasang breakpoint pada fungsi hitung_diskon.

3. Periksa nilai variabel:
   (pdb) p harga_setelah_diskon
   (pdb) p ppn
   (pdb) p total

## Temuan
Nilai PPN ditambahkan dua kali ke variabel total:
- total = harga_setelah_diskon + ppn
- total += ppn

## Kesimpulan
Bug disebabkan oleh penambahan variabel ppn sebanyak dua kali.
Solusi: hapus salah satu penambahan ppn.
