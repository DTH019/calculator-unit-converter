import unittest

from core.calculator import tinhtoan, CalculatorError

class TestCalculator(unittest.TestCase):
    def test_thu_tu_uu_tien(self):
        self.assertEqual(tinhtoan("2+3*4"), 14)
    def test_ngoac(self):
        self.assertEqual(tinhtoan("(2+3)*4"), 20)
    def test_dau_am(self):
        self.assertEqual(tinhtoan("-5+3"),-2)
    def test_luy_thua(self):
        self.assertEqual(tinhtoan("2**9"), 512)
    def test_chia_ra_so_tp(self):
        self.assertEqual(tinhtoan("30/4"),7.5)
    def test_IEEE_754(self):
        self.assertEqual(tinhtoan("0.1+0.3"),0.4)
    def test_ham (self):
        self.assertEqual(tinhtoan("sin(30)"),0.5)
        self.assertEqual(tinhtoan("cos(120)"),-0.5)
        self.assertEqual(tinhtoan("tan(45)"),1)
        self.assertEqual(tinhtoan("sqrt(49)"),7)
        self.assertEqual(tinhtoan("log(1000)"),3)
    def test_chia_khong(self):
        with self.assertRaises(CalculatorError):
            tinhtoan("1/0")
        with self.assertRaises(CalculatorError):
            tinhtoan("0**-1")
    def test_ngoai_mien_xac_dinh(self):
        with self.assertRaises(CalculatorError):
            tinhtoan("sqrt(-1)")
    def test_cu_phap_sai(self):
        for bieu_thuc in ["2+", "dth", "."]:
            with self.assertRaises(CalculatorError):
                tinhtoan(bieu_thuc)
    def test_chan_ma_doc_hai(self):
        with self.assertRaises(CalculatorError):
            tinhtoan('__import__("os")')
    def test_so_mu_lon(self):
        with self.assertRaises(CalculatorError):
            tinhtoan("9**9**9")
if __name__ == '__main__':
    unittest.main()