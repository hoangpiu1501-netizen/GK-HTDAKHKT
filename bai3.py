def c_to_f(c):
    return (c * 9 / 5) + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def usd_to_vnd(usd, rate):
    return usd * rate


def menu():
    print("\n===== MENU =====")
    print("1. Đổi độ C sang độ F")
    print("2. Đổi độ F sang độ C")
    print("3. Đổi USD sang VND")
    print("0. Thoát")


# ===== MAIN =====
while True:
    menu()
    
    choice = input("Chọn chức năng: ")
    
    if choice == "1":
        try:
            c = float(input("Nhập độ C: "))
            f = c_to_f(c)
            print(f"Kết quả: {f} F")
        except:
            print("Lỗi: Vui lòng nhập số!")

    elif choice == "2":
        try:
            f = float(input("Nhập độ F: "))
            c = f_to_c(f)
            print(f"Kết quả: {c} C")
        except:
            print("Lỗi: Vui lòng nhập số!")

    elif choice == "3":
        try:
            usd = float(input("Nhập USD: "))
            rate = float(input("Nhập tỷ giá (VND/USD): "))
            
            vnd = usd_to_vnd(usd, rate)
            print(f"Kết quả: {vnd} VND")
        except:
            print("Lỗi: Vui lòng nhập số!")

    elif choice == "0":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")