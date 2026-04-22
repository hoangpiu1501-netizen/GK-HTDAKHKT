import matplotlib.pyplot as plt


def tinh_doanh_thu(so_luong, bang_gia):
    doanh_thu = {}
    tong = 0

    for item in so_luong:
        doanh_thu_item = so_luong[item] * bang_gia[item]
        doanh_thu[item] = doanh_thu_item
        tong += doanh_thu_item

    return doanh_thu, tong


def ve_bieu_do(so_luong):
    ten_sp = list(so_luong.keys())
    so_luong_sp = list(so_luong.values())

    plt.bar(ten_sp, so_luong_sp)
    plt.title("So luong san pham da ban")
    plt.xlabel("San pham")
    plt.ylabel("So luong")

    plt.show()


# ===== MAIN =====
so_luong = {
    'Laptop': 10,
    'Mouse': 50,
    'Keyboard': 30
}

bang_gia = {
    'Laptop': 20000000,
    'Mouse': 200000,
    'Keyboard': 500000
}

# tính doanh thu
doanh_thu, tong = tinh_doanh_thu(so_luong, bang_gia)

print("Doanh thu từng mặt hàng:")
for item in doanh_thu:
    print(item, ":", doanh_thu[item], "VND")

print("\nTổng doanh thu:", tong, "VND")

# vẽ biểu đồ
ve_bieu_do(so_luong)