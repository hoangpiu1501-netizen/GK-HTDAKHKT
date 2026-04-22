import random


def tao_so_ngau_nhien():
    return random.randint(1, 100)


def goi_y(number):
    if number % 2 == 0:
        return "Gợi ý: Số đó là số chẵn"
    else:
        return "Gợi ý: Số đó là số lẻ"


def doc_ky_luc():
    try:
        file = open("ky_luc.txt", "r")
        diem = int(file.read())
        file.close()
        return diem
    except:
        return None


def ghi_ky_luc(diem_moi):
    file = open("ky_luc.txt", "w")
    file.write(str(diem_moi))
    file.close()


def game():
    so_can_doan = tao_so_ngau_nhien()
    max_turn = 7
    
    ky_luc = doc_ky_luc()
    
    print("===== TRÒ CHƠI ĐOÁN SỐ =====")
    
    if ky_luc is not None:
        print(f"Kỷ lục hiện tại: {ky_luc} lượt")
    
    print(goi_y(so_can_doan))
    
    for i in range(1, max_turn + 1):
        try:
            guess = int(input(f"Lượt {i} - Nhập số của bạn: "))
            
            if guess == so_can_doan:
                print("Chúc mừng! Bạn đoán đúng!")
                
                # kiểm tra kỷ lục
                if ky_luc is None or i < ky_luc:
                    print("Bạn đã lập kỷ lục mới!")
                    ghi_ky_luc(i)
                
                return
            
            elif guess < so_can_doan:
                print("Sai! Số cần tìm LỚN HƠN")
            else:
                print("Sai! Số cần tìm NHỎ HƠN")
        
        except:
            print("Lỗi: Vui lòng nhập số!")
    
    print(f"Bạn đã thua! Số đúng là: {so_can_doan}")


# ===== MAIN =====
game()