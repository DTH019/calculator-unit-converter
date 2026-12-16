import tkinter as tk
from struct import pack
from tkinter import ttk
from core.calculator import tinhtoan, CalculatorError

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
        ttk.Button(khung_nut,text="", command=self.tinh).grid(
            row=len(NUT_BAM),column=0,columnspan=5,sticky="ew",padx=2,pady=2,ipady=8
        )
    def bam_nut(self,nhan,gia_tri):
        self.thong_bao.config(text="")
        if nhan=="C":
            self.bieu_thuc.set("")
        elif nhan=="Del":
            self.bieu_thuc.set(self.bieu_thuc.get()[:-1])
        else:
            self.bieu_thuc.set(self.bieu_thuc.get()+gia_tri)
    def tinh(self):
        try:
            ket_qua=tinhtoan(self.bieu_thuc.get())
            self.bieu_thuc.set(str(ket_qua))
            self.thong_bao.config(text="")
        except CalculatorError as e:
            self.thong_bao.config(text=str(e))
class Tab_Chuyen_Doi(ttk.Frame):
    def __init__(self,cha):
        super().__init__(cha)
        ttk.Label(self,text="Tab Chuyển Đổi Đơn Vị").pack(pady=20)

class Ung_Dung(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Máy Tính & Chuyển Đổi Đơn Vị")
        self.geometry("400x400")
        self.resizable(False,False)

        tabs=ttk.Notebook(self)
        tabs.add(Tab_May_Tinh(tabs), text="Máy Tính")
        tabs.add(Tab_Chuyen_Doi(tabs), text="Chuyển Đổi")
        tabs.pack(fill="both",expand=True)