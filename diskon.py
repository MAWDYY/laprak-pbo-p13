import pdb
import unittest # Diperlukan untuk Unit Tests

# ==========================================================
# BAGIAN 1: LOGIKA LAYANAN (DiskonCalculator)
# ==========================================================

class DiskonCalculator:
    """Menghitung harga akhir setelah diskon."""

    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        # pdb.set_trace() # <- Untuk Debugging: Tempatkan di sini

        # --- BUG LOGIKA DISKON (PERBAIKAN SUDAH DITERAPKAN) ---
        # Untuk perbaikan, persentase harus dibagi 100
        jumlah_diskon = harga_awal * persentase_diskon / 100
        
        harga_akhir = harga_awal - jumlah_diskon
        
        return harga_akhir

# ==========================================================
# BAGIAN 2: UNIT TESTS (TestDiskonCalculator)
# ==========================================================

class TestDiskonCalculator(unittest.TestCase):

    def setUp(self):
        """Arrange: Siapkan instance Calculator."""
        self.calc = DiskonCalculator()

    def test_diskon_standar_10_persen(self):
        """Tes 1: Memastikan diskon 10% pada 1000 menghasilkan 900."""
        # ACT
        hasil = self.calc.hitung_diskon(1000, 10)
        # ASSERT
        self.assertEqual(hasil, 900.0)

    def test_diskon_nol(self):
        """Tes 2 (Equivalency): Memastikan diskon 0% tidak mengubah harga."""
        # ACT
        hasil = self.calc.hitung_diskon(500, 0)
        # ASSERT
        self.assertEqual(hasil, 500.0)

    def test_diskon_batas_atas(self):
        """Tes 3 (Boundary): Memastikan diskon 100% menghasilkan 0."""
        # ACT
        hasil = self.calc.hitung_diskon(750, 100)
        # ASSERT
        self.assertEqual(hasil, 0.0)

    def test_input_negatif(self):
        """Tes 4 (Boundary): Memastikan input diskon negatif. Harga tidak boleh turun."""
        # ACT
        hasil = self.calc.hitung_diskon(500, -5)
        # ASSERT
        # Harga tidak boleh turun (assertGreaterEqual) dari harga awal jika diskon negatif
        self.assertGreaterEqual(hasil, 500) 

# ==========================================================
# BAGIAN 3: EKSEKUSI UTAMA (Menggabungkan Test Runner dan Contoh Standar)
# ==========================================================

if __name__ == '__main__':
    
    print("--- Menjalankan Unit Tests ---")
    unittest.main(exit=False) # Jalankan semua tes

    print("\n--- Contoh Uji Coba Standar ---")
    calc = DiskonCalculator()
    # Input: 1000 - 10%. Hasil yang diharapkan: 900.0
    hasil = calc.hitung_diskon(1000, 10)
    print(f"Hasil hitung_diskon(1000, 10): {hasil}")
    # Output yang benar: 900.0