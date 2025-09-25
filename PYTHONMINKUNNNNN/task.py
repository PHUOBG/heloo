# N, k = map(int, input().split())
# lst = [int(i) for i in input().split()]
# alist = []
# sum = 0
# for i in lst:
#     if i % k == 0:
#         alist.append(i)
#         lst.remove(i)
# print(alist)
# # for j in range(1,len(lst)):
#     # sum = lst[0] + lst[j]
                  
#     # if sum%k == 0:
        
#         # alist.append(lst[0])
#         # alist.append(lst[j])
#         # lst.remove(lst[0])
# j = 1
# while j < len(lst):
#     j+=1
#     sum = lst[0]+lst[j]
#     if sum%k ==0:
#       alist.append(lst[0])
#       alist.append(lst[j])
#       lst.remove(lst[0])  


       
        
# print(alist)
# print(len(alist))
#--------------- lũy thừa --------------#
# def pow(a: int, n: int): 
#     if n == 0: 
#      return 1 
#     else: 
#      tmp = pow(a, n//2) 
#      return tmp * tmp * (1 if n % 2 == 0 else a)
     

# a, b = (int(x) for x in input().split(' '))
# print(pow(a, b))
# ----------------Quanvua--------------#
# dict = "abcdefgh"

# points=[]
# for i in range(0, 2) : points.append(input())

# coor=[list((dict.find(i[0])+1,int(i[1]))) for i in points ]
# print(coor)
# moves = []
# while True:
#     vec = list(map(lambda i,j: j-i, *coor))
#     print(vec)
#     if vec==[0,0]:
#         break
#     move = ""
#     if vec[0] > 0:
#         move+="R"
#         coor[0][0]+=1
#     elif vec[0] < 0:
#         move+="L"
#         coor[0][0]-=1
#     if vec[1] > 0:
#         move+="U"
#         coor[0][1]+=1
#     elif vec[1] <0:
#         move+="D"
#         coor[0][1]-=1
#     moves.append(move)
 
# print(len(moves))
# for i in moves:
#     print(i)
# ----------------------------------------
# times = int(input())
# matrix = []
# moves=[]
# number = []
# sum = 1
# k =[]
# d=0
# for i in range(0,times):
#     lst = [int(j) for j in input().split()]
#     matrix.append(lst)
# for i in range(-times+1,0):
#    tich = matrix[times-1][i]
#    k.append(tich)

# total = 1
# for i in range(0, len(k)):
#    total*= k[i]

# for i in range(0,times):
   
#     sum *= matrix[i][0]
    

# sums = sum*total
# if(sums%5!=0):
#     print(0)
# while(sums%5==0):
#     sums = sums/5
#     d+=1
#     print(d)


    
# for i in range(0,times-1):
#     move=""
#     move+="D"
#     moves.append(move)
# for i in range(0,times-1):
#     move=""
#     move+="R"
#     moves.append(move) 
# for i in moves:  
#     print(i, end = "") 
# --------------------------------------
# chars = "abcdefghijklmnopqrstuvwxyz"
# check_string = input()
# for i in range(1,len(check_string)):
#     if(3 > len(check_string) > 2 and check_string[i-1]==check_string[i]):
#         print("NO")
#     elif(len(check_string)==2 and check_string[i-1]==check_string[i]):
#         print("YES")
#     elif(check_string[0]==check_string[i]):
#         print("YES")
           
# for char in chars:
#   count = check_string.count(char)
#   if count >= 1:
#     print(char, count)
# ----------------------------------------
# from collections import Counter
# answer = []
# for i in range(0, int(input())):
#   s = input()
#   if s == s[0]*len(s):
#     answer.append("Yes")
#   else:
#     counts = Counter(s)
#     def find():
#       for j in range(0, len(s)-1):
#         for m in range(j+1, len(s)):
#           if s[j] == s[m]:
#             for _ in counts.keys():
#               if _ not in s[j:m+1]:
#                 answer.append("No")
#                 return False
#       answer.append("Yes")
#     find()
    
# for k in answer:
#   print(k)
# //////////////////////////////////////   

# times = int(input())
# lst = []


# for i in range(times):
#    x,y =map(int,input().split())
#    if y%x == 0 and y/x != 1:
#      a = y/x
#      if a**(1/2) != int(a**(1/2)) and a**(1/3) != int(a**(1/3)):
#         lst.append(1)
#         lst.append(int(a))
#      if a**(1/2) == int(a**(1/2)) and a**(1/4) != int(a**(1/4)):
#         lst.append(2)
#         lst.append(int(a**(1/2)))
#      if a**(1/3) == int(a**(1/3)):
#         lst.append(3)
#         lst.append(int(a**(1/3)))
#      if a**(1/4) == int(a**(1/4)):
#         lst.append(4)
#         lst.append(int(a**(1/4)))
#    elif y/x == 1:
#       lst.append(3)
#       lst.append(1)
#    elif x > y or y%x != 0:
#       lst.append(0)
#       lst.append(0)
# # lst = [0, 0, 3,3]

# for i in range(1,len(lst),2):
#    print(lst[i-1],lst[i])
# ////////////////////////////////////////////
# t = int(input())
# a = [int(i) for i in input().split()]

# lst=[]
# for i in range(0,t):
#     for j in range(1,t):
#         if a[i] == a[j]:
#             if i - j != 0:
#              lst.append(abs(i-j))
                 
#              if len(lst) == 0:
#               lst.append(-1)

# print(min(lst))
# b=213132 
# print(b%1000000-b%100
# for i in range(0, int(input())):

# Đà Nẵng 

# n,k = map(int, input().split())
# num = 0
# def DU(so):
#     dem = 0
#     for i in range(1,so+1):
#         if ( so % i == 0):
#             dem+=1
#     return dem 
# for i in range(1,n+1):
    
#     if (DU(i) == k):
#         num +=1
# print(num)
# -------------
# a = 1240
# print(len(str(a)))
# for i in range(0,int(input())): lst = [int(n) for n in input().split()] ; res = "YES" if sum(lst) >= 3 else "NO" ; print(res)

# Vi binh minh trong mat anh luon la em, la nguoi anh luon muon thay trong nhung giac mo


# -------------------------------------------------------------------------------------
# Buổi 1: 
# ghi chú 

# var - variable: biến - giá trị lưu giữ trong ngôn ngữ lập trình


# khai báo bằng phép gán
# biến xây dựng lên cấu trúc 

k = 100 # ( k -> 100 ) # giá trị hiện tại k là 100
k = 25 # ( 100 -> 25 ) # giá trị hiện tại k là 25
k = 30 # (25 -> 30)   giá trị hiện tại k là 30

b = 7



# Kiểu dữ liệu (hay dùng)
a = 100 # int
# interger - số nguyên
# 0 1 2 3 4 5 6 21 17 68

# 1.0 số thực

b = 2.2 # float - số thực 

c = True # boolean hoặc bool

# True - 1, False - 0
# - True và False

# is_walking = False
# if(press("D")):
#     is_walking = True

# framework 

# a = "...." hoặc '....'

d = "abcd" # string - xâu 
#(d -> "abcd")

# bên trong string là các char - character ( ký tự )
# mỗi cái gạch gọi là iterator

# d = "string"
# index - d[0] = "s", d[1] = "t"

s = "MKDC" # len(s) = 4 - length - độ dài

# len(d) - length - độ dài chuỗi
p = len(d)

# phần mềm nhập tên
# Nguyen Văn A - len(string đấy) - phần tử cuối cùng tring[len(sting) -1]

print(s[len(s)-1]) # -> "C"
# 1 + 2 = 3, 1 + 1 = 2

# print(s[3] + s[2]) - ghép xâu

p = d[2] # = "c"

# reverse_index

p = d[-1] # = "d"

# d[a:b] tương đương [a,b)

p = d[0:3] # "a" -> "c" = "abc"

q = "KienNgu"
print(q[1:4]) # ien


# ---------------------------------------------------------------------------------
# C++ ngôn ngữ lập trình bậc trung 

#python dễ học


# AC - Accepted : đạt (100%)
# WA - Wrong answer : đáp án sai (0%) - ý tưởng của ông chx chính xác
# TLE - Time Limit Error - thuật toán của ông chạy quá thời gian của test ( tùy thuộc số testcase giải được )
# RTE - (0%) - có khả năng ý tưởng ông đúng



# Chuyển đổi kiểu dữ liệu - ép kiểu dữ liệu
# int() - interger : số nguyên

# int(1.5) -> 1, int(2.0) -> 2, int(3.66666) -> 3


b = 1.5 # float
b = (int(b)) # ( b-> int(b) == int(1.5) -> 1)
print(int(b))

b = 1
b = float(b) # -> 1.0

# str()
# 2/3 = 1.333333333333333333333
a = 1.3333333333
a = str(a) # (a -> str(a) == "1.3333333333")
# print(a[0:5]) #1.333

# in ra 3 chữ số sau dấu phẩy của 1.3333

# Toán tử - Toán tử logic

num1 = 5
num2 = 1
sum = num1 % num2 # -> 0



# + - / *
# + : cộng , - : trừ, / : chia, * : nhân

# 4 / 2 = 2.0  phép chia trả về giá trị float
# 4 // 2 = 2   phép chia trả về int 

# a += b đồng nghĩa a = a + b
# a -= b đồng nghĩa a = a - b
# a *= b đồng nghĩa a = a*b

# // - phần nguyên ; % - chia dư - modulo 

# == ; >= ; > ; < ; <= ; and ; or ; !=  toán tử logic
# a = 2
# b = 2

# if( (a == b) and (a == 2) ):
#     print("a bằng b")

# if(True):
# if(False)


# if-elif-else
# cấu trúc rẽ nhánh - câu điều kiện

# ----- Câú trúc rẽ nhánh
# if(a >= b): print("Dúng")
# else: print("Sai")

# if(...):  nếu 
#     .....
# elif(....):
#     .....
# else:
      
# a = 3; b = 5
# if(a == b):
#     if(a == 2):        
#         print("lll")
#     else:
#         print("ppp")
# elif(a < b):
#     if(a == 3):
#         print("Ok") 
#     else:
#         print("NO OK") 
# else:           
#     print(a+b)


# a = 11

# if(a >= 0 and a < 10):
#     if(a != 6):
#         if(a == 7):
#             print("OKK")
#         else:
#             print("NO OK")
#     elif(a == 6):
#         print("YEs")
# else:
#     print("OK")




# len(s) - số các ký tự có trong s

# s = "6k" # len(s) = 2
# if(len(s) >= 3):
#     if(s[0] == "k"):
#         print("YES")
#     elif(s[0:3] == "dcv"):
#         print("NO")
# elif(len(s) < 3):
#     if(s[1] == "6"):
#         print("OK")
# else:
#     print("YEP")


# if( điều kiện ):
#     print(...)



# if( (a-b == 3) or (a%b == x)  ): - tối ưu câu điều kiện
# nhẹ hơn trước or, nặng hơn sau or 

# s = input() # string
# p = 3

# # ví dụ câu điều kiện
# if(p == len(s)):
#     print(s[0:p])
# elif(p > len(s)):
#     if(p - len(s) > 2):
#         print(s[0])
#     elif(p - len(s) > 0):
#         print(s[1])
# else:
#     print(s[1:p])


# index - reverse_index

# ktra bài cũ
# s = input()
# if(len(s) >= 3):
#     if(s[-1] == 'k'):
#         print("OK")
# else:
#     print("NO")



#reverse_index

# s = "hkts"
# s[-1] = 's'




# input - dữ liệu vào, output - dữ liệu ra

# dữ liệu vào là những gì ng dùng cho vào trong máy tính
# dữ liệu ra là những gì đã được xử lý


# input() - những cái nhập vào từ bàn phím lấy giá trị sau khi bấm enter
# print() - output - in ra màn hình 

# dữ vào - ra kiểu tệp


# biến = Kiểu_Dữ_Liệu(input())

# p = int(input()) # nhập vào số nguyên

# input() - nhập vào string - chuỗi
# int(input()) - nhập vào số nguyên
# float(input()) - nhập vào số thực
# a, b, c =  map(int, input().split())




# a, b = map(int, input().split())

# print(a+b)

# import math
# a, b = map(int,input().split())
# print(max(a,b))


# ----- chia đồng dư
# mod
# 3%2 == 1
# 10 % 5 == 0 
# 50 ô , vật 1 chiếm 24 ô - giá trị là cao nhất, vật 2 chiếm 12 ô - cao nhì, vật 3 chiếm 8 ô - cao ba

#(124 kim đồng hồ chỉ số mấy 124 % 24 = 4) 24*5 + 4


# Buổi 2

# Vòng lặp - dùng cho hầu hết các bài toán
# loại for, loại while -> trong khi

# for là vòng lặp có giới hạn ( khoảng củ thể ) *1

# while có điều kiện dừng




# for i in range(1,3,2) -> 1 
# for i in range(điểm đầu, điểm cuối (giá trị -1), step - bước nhảy)


# sum = 0
# for i in range(1,9, 2): # chạy i từ [0,9) bước nhảy 2
#     # a += 1 => a = a+1
#     if(i == 5):
#         break
#     sum += i
#     print(sum)
    

# tính tổng các chữ số trong chuỗi

# s = "ab223c"
# sum = 0
# # cách 1 index 
# # for i in range(0, len(s)):
# #     if(s[i].isnumeric()):
# #         sum += int(s[i])
# # print(sum)

# # cách 2  iterator 
# for i in s:
#     if(i.isnumeric()):
#         sum += int(i)
# print(sum)





# ------ for lồng 
# s = "12345"
# for i in range(0,2):
#     for j in range(0,3):
#         print(int(s[i]) + int(s[j]))

# tính tổng 1+2+3+4+...+n
# n = int(input())
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)


# n = int(input())
# print(int(n*(n+1)/2))

# Dãy cấp số cộng  s = n(u1 + un)/2

# while( điều kiện chạy ):
#     lệnh

#----- Dùng while
# sum = 0
# n = int(input())
# while(n > 0):
#     sum += n
#     n-=1
# print(sum)

#--- bài tập
# Bài 1 : tính tổng 1/1 + 1/2 + 1/3 + ... + 1/n
# n = int(input())
# sum = 0
# for i in range(1,n+1):
#     sum += 1/i
# print(sum)

# n = int(input()) 
# sum = 0
# while(n > 0):
#     sum += 1/n 
#     n -= 1 

# print(sum)

# Bài 2: Tính 1^2 + 2^2 + 3^2 + 4^2 + .... + n^2  ^: mũ
# n = int(input())
# sum = 0
# for i in range(1,n+1):
#     sum += i**2  (** : mũ hoặc dùng math.pow(x,y))
# print(sum)

# Bài 3  Tính tổng tất cả các số trong đoạn [a,b] với a,b là dữ liệu vào ( một đoạn, phân đoạn - segment )
# a, b = map(int, input().split())
# sum = 0
# for i in range(a,b+1):
#     sum += i
# print(sum)

# a, b = map(int, input().split())
# sum = 0

# while(b >= a):
#     sum += b
#     b -= 1

# Nếu muốn chỉ lấy tổng các số chẵn trong đoạn ?

# vòng lặp đi với câu điều kiện
# a, b = map(int, input().split())
# sum = 0
# for i in range(a, b+1):
#     if(i % 2 == 0):
#         sum += i 
# print(sum)


# Nếu tính tổng các chữ số lẻ 
# a,b = map(int, input().split())
# sum=0
# for i in range(a, b+1):
#     if(i % 2 != 0):
#         sum += i
# print(sum)

# Bài 4 : Đếm số lượng chữ số chẵn từ 1->n
# a = 0 # count
# n = int(input())
# for i in range(1, n+1): O(n)
#     if(i%2 == 0):
#        a += 1
# print(a)

# ----------------
# n = int(input())
# if(n%2 == 0):
#     print(int(n/2))
# else:
#     print(int(n-1/2))

# Bài 5 : Liệt kê các số các số âm trong đoạn [a,b]

# a,b = map(int, input().split())
# for i in range(a,b+1):
#     if(i < 0):
#         print(i, end = " ")


#while(điều kiện dừng):

# sum = 0
# i = 10
# while(i > 0):
#     print(sum)
#     if(i == 5):
#         break
#     i -= 1

# s = "abcd"
# for i in s:



# độ phức tạp bigO O() - thời gian
# 1 vòng for O(n) n : số lượng lần lặp
# 2 vòng for O(n^2) n : số lượng lặp 1 vòng 2 nếu = nhau
# còn nếu khác là O(n.m)

# tương tự n vòng lặp độ phức tạp xấp sỉ O(n^n)

# phép toán có công thức a+b; 1+2+3+4+...+n : n*(n+1)/2 O(1) nếu dùng vòng lặp for i in range(1, n+1) là O(n)



# ---- Mảng và nhập xuất mảng
# List - danh sách
# lst = [] # được coi là 1 kiểu dữ liệu đồng thời là một cấu trúc dữ liệu

# cấu trúc dữ liệu là để lưu trữ các kiểu dữ liệu mà trong đó các kiểu dữ liệu có thể khác nhau
ab = [1, 2, 3]



# arr = []


# arr.append(1) -> nhập phần tử vào mảng
# arr.append(3)
# print(arr[i]) -> In phần tử trong mảng vị trí (index i)
# arr.sort() -> sắp xếp mảng tăng dần
# print(arr)

# arr[0] * n - > arr = [0,0,0,......., 0] - n số 0
# a = [[], [], []] ma trận
# a = [int(x) for x in input().split()]
# 1 2 3 4 6 8 10
# print(sum(a))
# max, min

# for i in range(0, 4):
#    sum += a[i]

# cách nhập mảng
# a = []
# n = int(input()) # số lượng phần tử trong a
# while(n > 0):
#     a.append(int(input()))
#     n-=1
# print(a)


# a = [int(x) for x in input().split()]

# a = []
# n = int(input())
# for i in range(0, n):
#     a.append(int(input()))


# insert , pop, index, count

# insert : chèn
# a = [1,2,4] # list.insert(index, phần tử muốn chèn)

# pop - pop(index) 
# index()

# count() - đếm


# Buổi 3 :

#define ------ chương trình con , biến cục bộ, biến toàn cục
# tham số ( parameters ), đối số (arguments)

# tham số là các biến được khai báo trong ngoặc - nó được định nghĩa xác định các truyền vào(kiểu dữ liệu)
# tham số hình thức- xác định được cái truyền vào và xử lý ( định nghĩa ) - formal parameters
# tương tự biến cục bộ ( có giá trị bên trong hàm )

# đối số ( tham số thực sự ) là các biến hoặc giá trị đc truyền vào hàm khi thực hiện lời gọi hàm
# đối số có thể là biến,  gtri, địa chỉ nhg tham số chỉ có thể là biến
# vd gọi hàm max 

# tham trị ( pass by value ) trong đó chương trình sẽ tạo bản sao của biến, gửi nó tới hàm được gọi
# mọi thay đổi ko ảnh hưởng tới giá trị gốc  vd : đi photo ng ta có làm gì trên bản sao thì bản gốc
# vx nguyên vẹn  do đó tham trị như là gửi cho hàm một bản sao thôi 

# tham chiếu ( pass by reference ) : truyền thẳng địa chỉ hiện tại làm đối số, do đó mọi thay đổi ảnh
# hưởng tới bản gốc - ngy mượn tiền ( ngy như hàm đc gọi ) 

# // string - string C++ thì là các char - ký tự 
# // string -> int  int a = stoi(s) // char -> int  int a = char - '0'

# // + - * / : operator toán học     ++ , --
# // = += -= *= /=  toán tử gán   (Assignment Operators)
# // == >= <= !=   toán tử quan hệ    -> true/false
# // && ||     toán tử logic


a = [int(x) for x in input().split()]

def Dem(lst, n):
    cnt = 0
    for x in lst:
        if(x == n):
            cnt += 1
    return cnt

print(Dem(a,2))
    




# def Tên(Vật liệu):  - vật liệu : tham số
#     ///chế biến
#              ////
#     return sản phẩm

# def Sum(a,b):
#     c = a+b
#     return c

# a, b = map(int, input().split())

# print(Sum(a,b)) # -> a + b 

# def F(n):
#     k = 1
#     for i in range(2, n+1):
#         k *= i 
#     return k
# n = int(input())
# print(F(n))

# def Max(a,b):
#     if(a>b):
#         return a
#     else:
#         return b


# a, b = map(int, input().split())
# c, d = map(int, input().split())
# q = Max(a,b)
# print(Max(c,d))

# # math.max

# # q -> Max(a,b) = sản phẩm  
# print(q)



# a, b = map(int, input().split())
# c, d = map(int, input().split())

# if(a>b):
#     print(a)
# else:
#     print(b)

# if(c>d):
#     print(c)
# else:
#     print(d)




# hàm void 
# def Add(a):
#     a.append(2)

# a = [0,1]
# Add(a)
# print(a)





# def PrintList(x):
#  for i in range(0,2):
#     print(x[i])


# n! = 1.2.3.....n
n = 5
k = 4
# n!/(n-k)!*k!

# sum = 1
# sum2 = 1
# sum3 = 1
# for i in range(1,n+1):
#     sum = sum * i

# for i in range(1,n-k+1):
#     sum2 = sum2 * i

# for i in range(1,k+1):
#     sum3 = sum3 * i

# print(sum/sum2*sum3)

# biến toàn cục trạng thái ban đầu của nó là readonly - chỉ truy cập chứ không
# thay đổi được
# để thay đổi thêm global 

# Kỹ thuật đệ quy
def GiaiThua(x):
    if(x == 1): return 1
    return x*GiaiThua(x-1)

# print(GiaiThua(n)/GiaiThua(n-k)*GiaiThua(k))

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

#------ Dictionary và Mảng

# dict từ điển 
In4 = {} #dict

array = []
array.append(1) #array[0]

array.append(3) #array[1]
array.append(2) #array[2]
# array.sort()
sorted(array)


In4["age"] = 5
In4["Name"] = "Quan"
In4["Country"] = "VietNam"


# print(In4["Name"]) -> "Quan"

# Bài tập quy đổi thời gian = Đệ quy

# x = int(input())








x = 7
a = [1,6,5,7]
b = [1,1,1,1]
c = 6
i = 0
# Yêu cầu đề bài tìm x
def Find(x, mang, i):
    if(x[i] == mang): return i+1
    # length
    if(i > len(x)-2): 
        print("Ko có x")
        return
    return Find(x, mang, i + 1)

# print(Find(a,x,i))
# print(Find(b,x,i))


# n = int(input())
# a = n/3
# b = str(a)
# print(b[0:5])

# x = 1, x = 2

# n = int(input())
# if(  n > 2 or n % 20 != 0):

import math




# def fib(n):
#     dp = [0] * (n + 1)
#     dp[1] = 1
#     for i in range(2, n + 1):
#         dp[i] = dp[i - 1] + dp[i - 2]
#     return dp[n]


arr = [0] * n
# [0,0,0,0,0,...,0]

# for i in range(2000,3201):
#     if i%7==0 and i%5!=0:
#         print(i,",",end='')



# for i in range(2002, 3201, 7):
#     if(i%5 != 0):
#         print(i,",",end='')





# cau_do = [
#     [9,2,0,0,1,0,3,0,0],
#     [8,5,0,0,9,0,0,2,0],
#     [0,0,3,0,0,0,0,0,0],
#     [0,0,0,0,0,2,0,0,0],
#     [3,0,0,0,0,1,6,0,0],
#     [1,9,7,0,0,0,2,5,0],
#     [0,0,0,5,0,9,0,6,2],
#     [0,8,5,0,2,0,4,0,0],
#     [0,0,9,7,4,0,0,0,0]

# ]

# def in_sudoku(q):
#     for d in range(len(q)):
#         if d % 3 == 0 and d != 0:
#             print("---------")
#         for c in range(len(q[0])):
#             if c%3 == 0 and c != 0:
#                 print("| ", end = "")
#             if c == 8:
#                 print(str(q[d][c]))
#             else:
#                 print(str(q[d][c]) + " ", end = "")

# def giai(q):
#     tim_thay = tim_o_trong(q)
#     if not tim_thay:
#         return True
#     else:
#         d,c = tim_thay
#     for i in range(1,10):
#         if(kiem_tra(q,i,d,c)):
#             q[d][c] = i
#             if giai(q):
#                 return True
#             else:
#                 q[d][c] = 0
#     return False

# def tim_o_trong(q):
#     for d in range(len(q)):
#         for c in range(len(q[0])):
#             if(q[d][c] == 0):
#                 return d,c
#     return None

# def kiem_tra(q, gia_tri, dong, cot):
#     for i in range(len(q[0])):
#         if q[i][cot] == gia_tri and i != dong:
#             return False
#     for i in range(len(q)):
#         if(q[dong][i] == gia_tri and i != cot):
#             return False
#     x = cot //3
#     y = dong //3

#     for i in range(y*3, y*3 + 3):
#         for j in range(x*3, x*3 + 3):
#             if q[i][j] == gia_tri and i != dong and j != cot:
#                 return False
#     return True


# giai(cau_do)

# in_sudoku(cau_do)

# def Timer(x):
#     if(x<24): return round(x)

#     if(x >= 360*24):
#      print(int(x/(360*24)), "năm")
#      return Timer((x/(360*24) - int(x/(360*24)))*360*24)
#     elif(x >= 24*30):
#      print(int(x/(24*30)), "tháng")
#      return Timer((x/(24*30) - int(x/(24*30)))*24*30)
#     elif(x>=24):
#      print(int(x/24), "ngày")   
#      return Timer((x/24 - int(x/24))*24)

# print(Timer(x), "giờ")


x = int(input()) # đọc phần tử tìm kiếm 
a = [ int(x) for x in input().split()]


def l_s(a,x):
    for i in range(0, len(a) -1):
        if(a[i] == x):
            return i
    return -1 # không tìm thấy

























































      


   




   

