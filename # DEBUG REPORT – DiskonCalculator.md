# DEBUG REPORT – DiskonCalculator

## Tujuan
Menemukan bug perhitungan PPN 10% yang menyebabkan harga akhir menjadi lebih besar
dari seharusnya.

---

## Data Uji
- Harga awal: 100000
- Diskon: 10%

Ekspektasi:
- Harga setelah diskon: 90000
- PPN 10%: 9000
- Harga akhir seharusnya: 99000

Hasil aktual:
- Harga akhir: 108900

---

## Langkah Debugging Menggunakan pdb

### 1. Menambahkan breakpoint
```python
import pdb; pdb.set_trace()
