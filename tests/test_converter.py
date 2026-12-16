import unittest

from core.converter import chuyen_doi,ConverterError
class TestConverter(unittest.TestCase):
    def test_chieu_dai(self):
        self.assertEqual(chuyen_doi(100, "cm","m","length"),1)
        self.assertEqual(chuyen_doi(100,"m","nmile","length"),0.0539956803)
    def test_khoi_luong(self):
        self.assertEqual(chuyen_doi(15,"kg","lb","mass"),33.0687830688)
        self.assertEqual(chuyen_doi(20,"g","oz","mass"),0.7054673721)
    def test_nhiet_do(self):
        self.assertEqual(chuyen_doi(32,"F","C","temperature"),0)
        self.assertEqual(chuyen_doi(400,"K","C","temperature"), 127)
        self.assertEqual(chuyen_doi(-40,"C","F","temperature"), -40)

    def test_dien_tich(self):
        self.assertEqual(chuyen_doi(1, "m2", "cm2", "area"), 10000)
        self.assertEqual(chuyen_doi(1, "m2", "mm2", "area"), 1000000)
        self.assertEqual(chuyen_doi(1, "ha", "m2", "area"), 10000)
        self.assertEqual(chuyen_doi(1, "km2", "ha", "area"), 100)
    def test_cung_don_vi(self):
        self.assertEqual(chuyen_doi(100,"cm","cm","length"),100)
    def test_don_vi_sai(self):
        with self.assertRaises(ConverterError):
            chuyen_doi(100,"kg","cm","length")
    def test_nhom_sai(self):
        with self.assertRaises(ConverterError):
            chuyen_doi(100,"m","cm","dth")
    def test_duoi_abs_zero(self):
        with self.assertRaises(ConverterError):
            chuyen_doi(-300,"C","K","temperature")
if __name__ == '__main__':
    unittest.main()