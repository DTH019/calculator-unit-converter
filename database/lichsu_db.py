import sqlite3
from pathlib import Path

DB_PATH=Path(__file__).resolve().parent.parent/("lich_su.db")

def _chay(sql,tham_so=()):
    ketnoi=sqlite3.connect(DB_PATH)
    try:
        with ketnoi:
            return ketnoi.execute(sql,tham_so).fetchall()
    finally:
        ketnoi.close()
#tạo bảng
def khoi_tao():
    _chay(
        "CREATE TABLE IF NOT EXISTS lich_su("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "bieu_thuc TEXT NOT NULL,"
        "ket_qua TEXT NOT NULL,"
        "thoi_gian TEXT DEFAULT CURRENT_TIMESTAMP)")
def them(bieu_thuc, ket_qua):
    _chay("INSERT INTO lich_su(bieu_thuc,ket_qua) VALUES (?,?)",(bieu_thuc,str(ket_qua)),)

def lay_gan_day(so_luong=20):
    return _chay("SELECT bieu_thuc, ket_qua FROM lich_su ORDER BY id DESC LIMIT ?",(so_luong,))

def xoa_het():
    _chay("DELETE FROM lich_su")