def chuan_hoa_ten(ten):
    # B1: bỏ khoảng trắng dư
    ten = ten.strip()
    
    # B2: tách thành các từ
    words = ten.split()
    
    ket_qua = ""
    
    # B3: viết hoa chữ cái đầu mỗi từ
    for word in words:
        word = word.lower()
        word = word.capitalize()
        ket_qua += word + " "
    
    return ket_qua.strip()


def chuan_hoa_danh_sach(ds):
    ket_qua = []
    
    for ten in ds:
        ten_moi = chuan_hoa_ten(ten)
        ket_qua.append(ten_moi)
    
    return ket_qua


def lay_ten(ho_ten):
    words = ho_ten.split()
    return words[-1]   # lấy tên (từ cuối)


def sap_xep(ds):
    n = len(ds)
    
    # dùng bubble sort (style cơ bản, giống tư duy slide)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lay_ten(ds[j]) > lay_ten(ds[j + 1]):
                # đổi chỗ
                temp = ds[j]
                ds[j] = ds[j + 1]
                ds[j + 1] = temp
    
    return ds


# ===== MAIN =====
ds = [
    " nguYen vaN a ",
    "tRAn tHi b",
    "  le   van    c  ",
    "phAm   thi   d"
]

print("Danh sách ban đầu:")
for x in ds:
    print(x)

# chuẩn hóa
ds_chuan = chuan_hoa_danh_sach(ds)

print("\nSau khi chuẩn hóa:")
for x in ds_chuan:
    print(x)

# sắp xếp theo tên
ds_sap_xep = sap_xep(ds_chuan)

print("\nSau khi sắp xếp theo tên:")
for x in ds_sap_xep:
    print(x)