import math
import tkinter as tk
from tkinter import ttk
from core.calculator import tinhtoan, CalculatorError
from core.converter import chuyen_doi, ConverterError, lay_nhom, lay_don_vi
from database import lichsu_db


TEN_NHOM={
    "length":"Chiều dài",
    "mass":"Khối lượng",
    "area":"Diện tích",
    "temperature":"Nhiệt độ",
}

NUT_BAM=[
    [("sin","sin("),("cos","cos("),("tan","tan("),("log","log("),("√","sqrt(")],
    [("(","("),(")",")"),("^","^"),("C",""),("Del","")],
    [("7","7"),("8","8"),("9","9"),("÷", "÷"), ("×", "×")],
    [("4","4"),("5","5"),("6","6"),("-","-"),("+","+")],
    [("1","1"),("2","2"),("3","3"),("0","0"),(".",".")],
]

class Tab_May_Tinh(ttk.Frame):
    def __init__(self,cha):
        super().__init__(cha)
        self.bieu_thuc=tk.StringVar(value="")
        self.o_hien_thi=ttk.Entry(self,textvariable=self.bieu_thuc, font=("Arial",10),justify="right")
        self.o_hien_thi.pack(fill="x",padx=10,pady=(15,5))
        self.o_hien_thi.bind("<Return>",lambda su_kien: self.tinh())
        self.o_hien_thi.focus_set()

        self.thong_bao = ttk.Label(self,text="", foreground="red")
        self.thong_bao.pack(pady=(0,5))

        khung_nut =ttk.Frame(self)
        khung_nut.pack(padx=10,pady=5)
        for hang,dong in enumerate(NUT_BAM):
            for cot,(nhan,gia_tri) in enumerate(dong):
                ttk.Button(khung_nut,
                           text=nhan,
                           width=5,
                           command=lambda n=nhan,g=gia_tri: self.bam_nut(n,g),
                           ).grid(row=hang,column=cot,padx=2,pady=2,ipady=8)
        ttk.Button(khung_nut,text="=", command=self.tinh).grid(
            row=len(NUT_BAM),column=0,columnspan=5,sticky="ew",padx=2,pady=2,ipady=8
        )
        ttk.Button(khung_nut,text="Lịch sủ", command=self.mo_lich_su).grid(
            row=len(NUT_BAM)+1,column=0,columnspan=2,sticky="ew",padx=2,pady=2,ipady=6)

    def bam_nut(self,nhan,gia_tri):
        self.thong_bao.config(text="")
        if nhan=="C":
            self.bieu_thuc.set("")
        elif nhan=="Del":
            self.bieu_thuc.set(self.bieu_thuc.get()[:-1])
        else:
            self.bieu_thuc.set(self.bieu_thuc.get()+gia_tri)
    def tinh(self):
        bieu_thuc= self.bieu_thuc.get().strip()
        if not bieu_thuc:
            return
        try:
            ket_qua=tinhtoan(self.bieu_thuc.get())
            self.bieu_thuc.set(str(ket_qua))
            self.thong_bao.config(text="")
            lichsu_db.them(bieu_thuc, str(ket_qua))
        except CalculatorError as e:
            self.thong_bao.config(text=str(e))
    def mo_lich_su(self):
        cua_so=tk.Toplevel(self)
        cua_so.title("Lịch sử tính toán")
        cua_so.geometry("320x300")

        danh_sach=tk.Listbox(cua_so)
        danh_sach.pack(fill="both",expand=True,padx=10,pady=10)
        def reload():
            danh_sach.delete(0,tk.END)
            for bieu_thuc, ket_qua in lichsu_db.lay_gan_day():
                danh_sach.insert(tk.END,f"{bieu_thuc} = {ket_qua}")
        def delete_lich_su():
            lichsu_db.xoa_het()
            reload()
        reload()
        ttk.Button(cua_so,text="Xoá lịch sử",command=delete_lich_su).pack(pady=(0,10))
class Tab_Chuyen_Doi(ttk.Frame):
    def __init__(self,cha):
        super().__init__(cha)
        self.ds_nhom=lay_nhom()
        ttk.Label(self,text="Loại Đơn Vị:").pack(anchor="w",padx=15,pady=(15,2))
        self.o_nhom=ttk.Combobox(self,state="readonly",values=[TEN_NHOM.get(n,n) for n in self.ds_nhom])
        self.o_nhom.current(0)
        self.o_nhom.bind("<<ComboboxSelected>>", lambda su_kien: self.doi_nhom())

        ttk.Label(self,text="Giá trị:").pack(anchor="w",padx=15,pady=(10,2))
        self.o_gia_tri=ttk.Entry(self, font=("Arial",14))
        self.o_gia_tri.pack(fill="x",padx=15)
        self.o_gia_tri.bind("<Return>",lambda su_kien: self.doi())

        khung=ttk.Frame(self)
        khung.pack(fill="x",padx=10,pady=5)
        ttk.Label(khung,text="Từ:").grid(row=0,column=0,sticky="w")
        ttk.Label(khung,text="Sang:").grid(row=0,column=1,sticky="w",padx=(10,0))
        self.o_tu=ttk.Combobox(khung, state="readonly",width=12)
        self.o_sang=ttk.Combobox(khung, state="readonly",width=12)
        self.o_tu.grid(row=1,column=0)
        self.o_sang.grid(row=1,column=1,padx=(10,0))

        ttk.Button(self,text="Đổi",command=self.doi).pack(pady=5,ipady=5)

        self.nhan_ket_qua=ttk.Label(self,text="",font=("Arial",14,"bold"))
        self.nhan_ket_qua.pack(pady=(10,0))
        self.thong_bao = ttk.Label(self,text="",foreground="red")
        self.thong_bao.pack()
        self.doi_nhom()

    def nhom_hien_tai(self):
        return self.ds_nhom[self.o_nhom.current()]

    def doi_nhom(self):
        don_vi=lay_don_vi(self.nhom_hien_tai())
        self.o_tu["values"]=don_vi
        self.o_sang["values"]=don_vi
        self.o_tu.current(0)
        self.o_nhom.pack(fill="x",padx=15)
        self.o_sang.current(1 if len(don_vi)>1 else 0)
        self.nhan_ket_qua.config(text="")
        self.thong_bao.config(text="")
    def doi(self):
        self.nhan_ket_qua.config(text="")
        self.thong_bao.config(text="")

        nhap= self.o_gia_tri.get().strip()
        try:
            gia_tri=float(nhap.replace(",","."))
            if not math.isfinite(gia_tri):
                raise ValueError
        except ValueError:
            self.thong_bao.config(text="Vui lòng nhập một số hợp lệ")
            return
        tu,sang=self.o_tu.get(),self.o_sang.get()
        try:
            ket_qua=chuyen_doi(gia_tri,tu,sang,self.nhom_hien_tai())
        except ConverterError as e:
            self.thong_bao.config(text=str(e))
            return
        self.nhan_ket_qua.config(text=f"{nhap} {tu}={ket_qua} {sang}")
class Ung_Dung(tk.Tk):
    def __init__(self):
        super().__init__()
        lichsu_db.khoi_tao()
        self.title("Máy Tính & Chuyển Đổi Đơn Vị")
        self.geometry("360x480")
        self.resizable(False,False)

        tabs=ttk.Notebook(self)
        tabs.add(Tab_May_Tinh(tabs), text="Máy Tính")
        tabs.add(Tab_Chuyen_Doi(tabs), text="Chuyển Đổi")
        tabs.pack(fill="both",expand=True)