import random
import time
# ------- material -------
data = {}

treu_nguoi = 0
x = 1

def Random():
    return random.randint(5,8) 

# another random
# def random_vietnam_phone_number():
#     prefix = ["086", "096", "097", "098", "032", "033", "034", "035", "036", "037", "038", "039", "081", "082", "083", "084", "085", "088", "090"]
#     return random.choice(prefix) + "".join([str(random.randint(0, 9)) for _ in range(7)])

# current_phone_number = 0



# ---------- main ----------
# Admin
def Admin():
    admin = int(input())
    if(admin == 1):
        print(data)
        Admin()
    if(admin == 2):
        Display()
    
    


# Kiểm tra số điện thoại 
def Check(n):
    return n.startswith("0") and len(n) in [10,11]


# Mở đầu
def Start():

    # global current_phone_number
    # current_phone_number = random_vietnam_phone_number()
    
    print(f"{'-'*25} Chào mừng đã đến với quán ăn Chim to dần {'-'*25}\n{' '*12}Có vẻ các bạn rất thích quán tôi nên mới chọn các món ăn liên quan tới chim,\n{' '*27}chúng tôi sẽ không làm bạn thất vọng")
    print()
    
    Display()


# màn hình khi quá tức giận 
def DisPlay2():
    print("Không có tiền à")
    time.sleep(1)
    print("À", end = "")
    for i in range(5):
        print(f"{'.'*i}")
        time.sleep(0.5)

    print("THÔI")
    time.sleep(1.125)
    print("Đi ăn rác đi nhé!!!")
    return

# màn hình chính
def Display():
    print(f"{' '*12}Trước tiên để có thể thưởng thức đặc sản bên tôi các bạn cần chọn bàn trước")
    print("Chọn (1) để đặt bàn và (2) để hủy bàn")
    Choose()

# Chọn phương án ( Bước 2 )
def Choose():
    global treu_nguoi
    a = input("Chọn một trong hai phương thức : ")
    if(a == "1"):
        Method1()
    elif(a == "2"):
        Method2()
    elif(a == "09042006"):
        Admin()
    else:
        if(treu_nguoi == 0 or treu_nguoi == 1):
              print("Yêu cầu nghiêm túc !!!")
              treu_nguoi += 1
              Display()
        elif(treu_nguoi >= 4):
              treu_nguoi += 1
              print("Yêu cầu bạn sang quán khác ăn")
              DisPlay2()
        


# Chọn phương án

def Method1():
    # global current_phone_number
    
    phone_number = input("Nhập số điện thoại: ")
    # current_phone_number = phone_number
   

    if(Check(phone_number) and (phone_number not in data.values())):
        Set(phone_number)
        # print(data)
        Dish(phone_number)

    elif(Check(phone_number) and (phone_number in data.values())):
        print("Số điện thoại đã có sẵn")
        # if(phone_number == current_phone_number):
        print(f"Bạn muốn đặt thêm bàn chứ?")
        Set(phone_number) # chọn bàn
            # print(data)
        Dish(phone_number)
        # else:
            # print("Rất tiếc sdt không trùng khớp với số của bạn, mời bạn nhập lại sdt") 
            # print("LƯU Ý : Dùng số điện thoại bạn vừa dùng để đặt bàn")   
            # Method1()
    else:
        print("Số điện thoại không hợp lệ, yêu cần chọn lại")
        Method1()
    


def Method2():
    global treu_nguoi
    phone_number = input("Nhập số điện thoại: ")
    # global current_phone_number
    # if(current_phone_number == 0):
    #     phone_number = input("Nhập số điện thoại: ")
    # else:
    #     phone_number = current_phone_number
    if(Check(phone_number) and (phone_number in data.values())):
        print("Xác nhận hủy bàn")
        for x in data:
            if data[x] == phone_number :
              data[x] = 0
        current_phone_number = 0
        Start()
    else:
        print("Số điện thoại chưa tồn tại bạn có muốn đặt bàn chứ ?")
        print("Chọn (0) để quay về màn hình chính và (1) để đặt bàn")
        b = int(input("Chọn phương án: "))
        if(b == 0):
            Start()
        elif(b == 1):
            Method1()
        else:
            if(treu_nguoi == 0):
              print("Yêu cầu nghiêm túc !!!")
              treu_nguoi += 1
              Display()
            elif(treu_nguoi >= 4):
              treu_nguoi += 1
              print("Yêu cầu bạn sang quán khác ăn")
              DisPlay2()


def Set(phone_number):
    print("Chọn một trong những bàn trống sau: ")
    for x in data:
        if(data[x] == 0):
            print(x, end = " ")
    print()
    choice = input("Bạn muốn bàn nào (Vd: ban1): ")
    data[choice] = phone_number
  


# Chọn món ăn
def Dish(phone_number):
    global x
    
    print(f"Chúc mừng vị khách thứ {x} đặt chân vào quán, đã may mắn được một bữa ăn free từ chúng tôi ( thực ra phần mềm không có chức năng quản lý tiền )")
    x += 1

    time.sleep(1)

    print("Thực đơn gồm: " )
    menu = ["cáo xào me", "hải cẩu nhồi voi ma mút", "vỏ ve sầu", "da Trăn", "lẩu Thái"]

    for i in range(len(menu)):
        print(f"{i+1}. {menu[i]}")
    cc = input("Nhập những món bạn muốn: ")
    Eating()
    
    
    

# Ăn uống
def Eating():

    print("Đang ăn", end = ""); time.sleep(0.25); print(".", end = ""); time.sleep(0.5); print(".", end = ""); time.sleep(0.5); print(".", end = ""); time.sleep(0.5); print(".", end = ""); time.sleep(0.5); print(".", end = "\n")

    print("ĐÃ ĐỜI, bạn có muốn trả bàn (0) để về màn hình chính và (1) để trả bàn")
    d = int(input("Chọn điều bạn muốn làm bây giờ: "))

    Method2() if d == 1 else Start()
    
def main():
    # Nhập bàn ăn - qui tắc ( nên theo bàn(x) với x là các số nguyên 1 -> n)
    
    for i in range(1, Random()):
        data["ban" + str(i)] = 0
    
    # a = list(input().split())
    # data = dict.fromkeys(a, 0)
    # print(data)
    Start()


if __name__ == "__main__":
    main()



    
