def nhap_du_lieu():
    danh_sach = []
    
    n = int(input("Nhập số lượng món hàng: "))
    
    for i in range(n):
        ten = input(f"Nhập tên món hàng {i+1}: ")
        gia = float(input(f"Nhập giá tiền của {ten}: "))
        
        danh_sach.append((ten, gia))
    
    return danh_sach


def tinh_tong(danh_sach):
    tong = 0
    
    for item in danh_sach:
        tong += item[1]
    
    return tong


def tim_max(danh_sach):
    max_item = danh_sach[0]
    
    for item in danh_sach:
        if item[1] > max_item[1]:
            max_item = item
    
    return max_item


def ghi_file(danh_sach, tong, max_item):
    file = open("chi_tieu.txt", "w", encoding="utf-8")
    
    file.write("DANH SÁCH CHI TIÊU\n")
    
    for item in danh_sach:
        file.write(f"{item[0]} - {item[1]} VND\n")
    
    file.write(f"\nTổng tiền: {tong} VND\n")
    file.write(f"Món đắt nhất: {max_item[0]} - {max_item[1]} VND\n")
    
    file.close()


# ===== MAIN =====
ds = nhap_du_lieu()

tong_tien = tinh_tong(ds)
max_item = tim_max(ds)

ghi_file(ds, tong_tien, max_item)

print("Đã ghi file chi_tieu.txt thành công!")