import tempfile
import unittest
from pathlib import Path

from database import lichsu_db


class TestLichsuDB(unittest.TestCase):
    def setUp(self):
        self.thu_muc= tempfile.TemporaryDirectory()
        self.db_cu= lichsu_db.DB_PATH
        lichsu_db.DB_PATH= Path(self.thu_muc.name)/"thu.db"
        lichsu_db.khoi_tao()

    def tearDown(self):
        lichsu_db.DB_PATH= self.db_cu
        self.thu_muc.cleanup()

    def test_first_null(self):
        self.assertEqual(lichsu_db.lay_gan_day(),[])

    def test_latest(self):
        lichsu_db.them("2+2",4)
        lichsu_db.them("2*9",512)
        self.assertEqual(lichsu_db.lay_gan_day(),[("2*9","512"),("2+2","4")])
    def test_gioi_han_so_luong(self):
        for i in range(5):
            lichsu_db.them(f"{i}+0",i)
        self.assertEqual(len(lichsu_db.lay_gan_day(3)),3)
    def test_xoa_het(self):
        lichsu_db.them("1+1",2)
        lichsu_db.xoa_het()
        self.assertEqual(lichsu_db.lay_gan_day(),[])

    def test_ky_tu_dac_biet(self):
        lichsu_db.them("1';DROP TABLE lich_su;--","x")
        self.assertEqual(len(lichsu_db.lay_gan_day()),1)
    def test_khoi_tao_2_lan_khong_mat_data(self):
        lichsu_db.them("3*4",12)
        lichsu_db.khoi_tao()
        self.assertEqual(len(lichsu_db.lay_gan_day()),1)

if __name__=="__main__":
    unittest.main()