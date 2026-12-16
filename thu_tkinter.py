import tkinter as tk

from core.calculator import tinhtoan, CalculatorError

def bam_tinh():
    bieu_thuc=o_nhap.get()
    try:
        ket_qua=tinhtoan(bieu_thuc)
        nhan_ket_qua.config(text=f"Kết quả:{ket_qua}")
    except CalculatorError as e:
        nhan_ket_qua.config(text=f"Lỗi:{e}")

cua_so=tk.Tk()
cua_so.title("Thử tkinter")
cua_so.geometry("320x160")
tk.Label(cua_so,text="Nhập biểu thức cần tính:").pack(pady=(10,0))
o_nhap=tk.Entry(cua_so)
o_nhap.pack(pady=5)
tk.Button(cua_so,text="Tính",command=bam_tinh).pack()
nhan_ket_qua = tk.Label(cua_so,text="Kết quả:")
nhan_ket_qua.pack(pady=10)
cua_so.bind("<Return>", lambda e: bam_tinh())

cua_so.mainloop()