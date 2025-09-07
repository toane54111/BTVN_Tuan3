import tkinter as tk
from tkinter import messagebox
from collections import deque

CO = 8
O = 60
DEN = "#000000"
TRANG = "#ffffff"
HAU = "♛"
MAU_HAU = "#fe37a1"

cua_so = tk.Tk()
cua_so.title("8 Quân Hậu")
cua_so.resizable(False, False)

ban_trai = tk.Canvas(cua_so, width=CO*O, height=CO*O)
ban_trai.grid(row=0, column=0, padx=10, pady=10)

ban_phai = tk.Canvas(cua_so, width=CO*O, height=CO*O)
ban_phai.grid(row=0, column=1, padx=10, pady=10)

nut = tk.Button(cua_so, text="Tìm trạng thái đích bằng BFS")
nut.grid(row=1, column=0, columnspan=2, pady=10)

hau_dat = set()
hau_ket_qua = set()

def ve_ban(ban, danh_sach=None, hau=None):
    ban.delete("all")
    for r in range(CO):
        for c in range(CO):
            x0, y0 = c*O, r*O
            x1, y1 = x0+O, y0+O
            nen = TRANG if (r+c) % 2 == 0 else DEN
            if danh_sach and (r,c) in danh_sach:
                nen = "#f4ae82"
            ban.create_rectangle(x0, y0, x1, y1, fill=nen, outline="black")
    if hau:
        for (r,c) in hau:
            x = c*O + O//2
            y = r*O + O//2
            ban.create_text(x, y, text=HAU, font=("Segoe UI Symbol", int(O*0.6)),fill = MAU_HAU)

def an_chuot(event):
    c = event.x // O
    r = event.y // O
    if (r, c) in hau_dat:  
        hau_dat.remove((r, c))
    else:
        if hop_le(r, c, hau_dat):
            hau_dat.add((r, c))
        else:
            messagebox.showwarning("Cảnh báo", "Ô này không hợp lệ để đặt hậu!")
    cap_nhat()


def hop_le(r, c, hau_set):
    for (rq, cq) in hau_set:
        if rq == r or cq == c:
            return False
        if abs(rq - r) == abs(cq - c):
            return False
    return True

def cap_nhat():
    ve_ban(ban_phai, hau=hau_ket_qua)
    khong_an_toan = set()
    for r in range(CO):
        for c in range(CO):
            if (r,c) in hau_dat or not hop_le(r, c, hau_dat):
                khong_an_toan.add((r,c))
    ve_ban(ban_trai, danh_sach=khong_an_toan, hau=hau_dat)

def bfs_tim_trang_thai_dich():
    trang_thai_ban_dau = tuple(sorted(hau_dat))
    so_hau_ban_dau = len(trang_thai_ban_dau)
    
    if so_hau_ban_dau == CO:
        messagebox.showinfo("Thông báo", "Bàn cờ đã có đủ 8 quân hậu!")
        return
    
    queue = deque([(trang_thai_ban_dau, so_hau_ban_dau)])
    da_tham = set()
    da_tham.add(trang_thai_ban_dau)
    
    trang_thai_tot_nhat = trang_thai_ban_dau
    so_hau_tot_nhat = so_hau_ban_dau
    
    while queue:
        trang_thai_hien_tai, so_hau = queue.popleft()
        
        if so_hau == CO:
            hau_ket_qua.clear()
            hau_ket_qua.update(trang_thai_hien_tai)
            cap_nhat()
            messagebox.showinfo("Thành công", "Đã tìm thấy giải pháp với 8 quân hậu!")
            return
        
        if so_hau > so_hau_tot_nhat:
            so_hau_tot_nhat = so_hau
            trang_thai_tot_nhat = trang_thai_hien_tai
        
        for r in range(CO):
            for c in range(CO):
                if (r, c) not in trang_thai_hien_tai and hop_le(r, c, trang_thai_hien_tai):
                    trang_thai_moi = tuple(sorted(trang_thai_hien_tai + ((r, c),)))
                    
                    if trang_thai_moi not in da_tham:
                        da_tham.add(trang_thai_moi)
                        queue.append((trang_thai_moi, so_hau + 1))
    
    hau_ket_qua.clear()
    hau_ket_qua.update(trang_thai_tot_nhat)
    cap_nhat()
    
    if so_hau_tot_nhat == CO:
        messagebox.showinfo("Thành công", "Đã tìm thấy giải pháp với 8 quân hậu!")
    else:
        messagebox.showinfo("Thông báo", 
                           f"Không thể đặt đủ 8 quân hậu từ trạng thái ban đầu!\n"
                           f"Số quân hậu ban đầu: {so_hau_ban_dau}\n"
                           f"Số quân hậu tối đa có thể đặt: {so_hau_tot_nhat}")

ban_trai.bind("<Button-1>", an_chuot)
nut.config(command=bfs_tim_trang_thai_dich)

ve_ban(ban_trai)
ve_ban(ban_phai)

cua_so.mainloop()