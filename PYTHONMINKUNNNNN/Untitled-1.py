
# import math
# sqrt() - square root - căn

# a ** (1/2)
# Ex : a = 4 
#      print(int(math.sqrt(a))) -> 2

# ceil() - làm tròn lên 1.2 -> 2
# floor() - làm tròn xuống 1.2 -> 1
# pow(a,b) a^b - power - lũy thừa -> pow(2,2) 2^2 = 4  tương tự a**b
# abs() - trị tuyệt đối - abstract   -> abs(1) = 1, abs(-1) = 1 
# min() -> min(a,b,c) : số nhỏ nhất trong các số # ko cần sử dụng .math
# max() -> số lơn lớn nhất

# def max(x, y):
#     if(x > y):
#         return x
#     else:
#         return y

# x, y = map(int, input().split())
# print(max(x,y))



# tư duy lối mòn 

def fibo(n):
    if(n <= 1): # đk dừng
        return n
    return fibo(n-1) + fibo(n-2)

def Sum(n):
    if(n == 1): # đk dừng
        return 1
    return n + sum(n-1) # cthuc truy hồi

def F(n):
    if(n == 1): # 1 : điều kiện dừng 
        return 1
    return n*F(n-1) # 2 : công thức truy hồi


def Su(n):
    if(n < 10): 
        return n
    return n%10 + Su(int(n/10)) 


import math
# LCM bội chung nhỏ nhất - 
# GCD ước chung lớn nhất - Greatest Common Divisor
# a = math.gcd(10,12) # giải thuật đệ quy

# giải thuật Euclid tính GCD
# def GCD(a,b): # ước chung lớn nhất
#     if(b == 0): return(a)
#     return GCD(b, a%b)

# def LCM(a,b): # bội chung nhỏ nhất
#     return int(a*b/GCD(a,b))

# a, b = map(int, input().split())
# if(a>=b):
#     print(GCD(a,b) ,end = " ")
#     print(LCM(a,b))
# else:
#     print(GCD(b,a) ,end = " ")
#     print(LCM(b,a))

# def sum(n):
#     if(n==1): return 1
#     return 1.0 /n + sum(n-1)
# n = int(input())
# s = sum(n)





# lấy 3 số sau dấy phẩy
# print("{:.3f}".format(s))






# bt về vòng lặp -> đệ quy 
# 1: tìm giá trị nhỏ nhất : điều kiện dừng
# 2: tìm công thức truy hồi


# đệ quy (bitmask) - cấu trúc dữ liệu 


# Kỹ thuật đếm phân phối (sắp xếp đếm) - Trick - counting sort

# a = [1,2,2,1,3]

# b = [0] * 1000000001 (4*10^8)

# for x in a:
#     b[x] += 1

# # for i in range(0, len(a)):
# #     b[a[i]] += 1
# k = max(a)
# i = 0; j = 0
# while(i <= k and j < len(a)):
#     while b[i] > 0:

#         b[i] -= 1
#         a[j] = i
#         j += 1
#     i += 1
# print(a)


# O(n)
# Độ phức tạp không gian O(n)
# a = [1,4,1,2,7,5,2]
# out = [0]* len(a)
# max_e = max(a); min_e = min(a)
# dis = max_e - min_e + 1
# count = [0] * dis

# for i in range(0, len(a)):
#     count[a[i] - min_e] += 1

# for i in range(1, len(count)):
#     count[i] += count[i-1]

# for i in range(len(a)-1, -1, -1):
#     out[count[a[i] - min_e] - 1] = a[i]
#     count[a[i] - min_e] -= 1

# for i in range(0, len(a)):
#     a[i] = out[i]
# print(out)


# Bubble sort - sắp xếp nổi bọt O(n^2)

# a = [1,4,1,2,7,5,2]
# for i in range(len(a)):
#     for j in range(0, len(a) - i - 1):
#         if(a[j] > a[j+1]):
#             a[j], a[j+1] = a[j+1], a[j]
# print(a)



#-----------------------------------------
# Số học trong lập trình thi đấu 
# 1. Đồng dư thức - modulo
# đồng dư thức chính là chia lấy dư

# modun  
# a = b( mod n ) hiểu là a = b%n -> a-b = k.n

# (a+b) % m = ((a%m)+(b%m))%m
# (a-b) % m = ((a%m)+(b%m))%m
# (a.b) % m = ((a%m).(b%m))%m
# (a**b)% m = ((a%m)**b)%m)%m


# (a/b) % m = ((a%m)*((b**-1)%m))%m => x.x^-1 % y = 1 => x.x^-1 + y.b = 1

# GCD chính là ước chung lớn nhất (UCLN)
# LCM chính là bội chung nhỏ nhất (BCNN)

# giải thuật " ngây thơ "
# for i in range(đầu, cuối - 1, bước nhảy)
# a, b = map(int, input().split())

# # O(min(a,b)) tương đương O(n)
# def GCD(a,b):
#    for i in range(min(a,b), 1, -1):
#        if(a%i == 0 and b%i == 0):
#           return i

# def GCD2(a,b):
#     while True:
#         if x < y:
#             x,y = y,x # swap x,y = y,x ( x-> y; y -> x) 
#            # sai  # x = y
#            # sai  # y = x
#         if(y==0):
#             return x
#         x,y = x-y, y

# # print(GCD(a,b))

# # Giải thuật euclid  O(log(Max(a,b)))
# def gcd(a,b):
#     while b:
#         a,b = b, a%b
#     return a


# # giải thuật euclid mở rộng ( extended euclid )
# # GCD(a,b) = a.x + b.y
# #  x = 1, y = 0 , B = 0 => x = 1

# d = gcd(a,b) # d = ước chung lớn nhất 
# x,y = 0,1 
# def e_E(a,b):
#     global x,y 
#     global d

#     if(b == 0):
#         d = a
#         x = 1
#         y = 0
#     else:
#         e_E(b%a,a)
#         tmp = y
#         y = x
#         x = tmp - int((a/b))*x

# e_E(a,b)
# print(x, y)

# # ax + by = gcd(a,b)
# # mà gcd(a,b) = gcd(b%a, a) (1)

# # ta có gcd(b%a, a) = (b%a).x1 + a.y1
# # => từ (1) ax + by = (b%a).x1 + a.y1
# # có b%a = (b-int(b/a).a)
# # => ax + by = (b- int(b/a).a).x1 + a.y1
# # <=> ax + by = b.x1 - int(b/a).a.x1 + a.y1
# # nhóm a => ax + by = a.(y1 - int(b/a).x1) + b.x1
# # do đó x = (y1 - int(b/a).x1); y = x1

# A, M = map(int, input().split())
# x,y = 0, 1
# def extended_E(a,b):
#     global x, y # biến toàn cục

#     if(a == 0):
#         x = 0
#         y = 1
#         return b
#     gcd = extended_E(b % a , a)
#     x1 = x # biến cục bộ
#     y1 = y

#     x = y1 - (b//a)* x1
#     y = x1

#     return gcd



# def Inverse(A, M):
#     g = extended_E(A,M)

#     if(g != 1):
#         print("ko có")
#     else:
#         res = (x % M + M)%M

#         print(res)


# Inverse(A, M) # A.x = 1 (mod M)   x = A^-1
# # (12/4)%100
# # ((12%100)*(Inverse(4,100)))%100


# # a = gì đó
# # pow(a, -1)




# C++ -10^18 -> 10^18 32-bit-interger


# số nguyên tố là số > 1, chỉ có ước là 1 và chính nó

# giải thuật ngây thơ
# n = 17
# if(n <= 1):
#     print("NO")
# for i in range(2,n):
#     if(n % i):
#         print("NO")
#         break
#     print("YES")
# # O(n)

# # O(căn(n))
# # giải thuật cải tiến
# def isPrime(n):
#     if(n <= 1):
#         return False
#     for i in range(2, int(n**(1/2))+1):
#         if(n% i == 0):
#             return False
#         return True
    
# # Sàng nguyên tố
# #O(n*log(n))
# isPrime[True]*(10**9)
# p = 2
# while(p*p <= 10**9):
#     if(isPrime[p] == True):
#         for i in range(p*p, 10**9 + 1, p):
#             isPrime[i] = False
#     p+=1


# prime factorize : phân tích ra thừa số nguyên tố
# n = int(input())
# a = []
# cnt = 0
# while(n % 2 == 0):
#     cnt += 1
#     n //= 2
# if(cnt != 0):
#     a.append(cnt)
#     cnt = 0
# for i in range(3, int(n**(1/2)), 2):
#     while(n % i == 0):
#         cnt+=1
#         n //= i 
        
#     if(cnt != 0):
#         a.append(cnt)
#         cnt = 0
# if(n > 1):
#     a.append(1)
# total = 1

# for i in range(len(a)):
#     total *= (a[i] +1)

# total -= len(a)
# print(total)


# bài 4 : TẶNG QUÀ (THPT Hòa Bình)

# sidling window : cửa sổ trượt - kỹ thuật 

n, k = map(int, input().split())

length = n+1 # length = 0

a = [int(x) for x in input().split()]

l, r = 0,0
tempSum = 0

# O(n)
for r in range(n):
    tempSum += a[r]
    
    while(tempSum >= k):
        length = min(length, (r-l+1))
        tempSum -= a[l]
        l += 1

print(0 if length == (n+1) else length)




























   

    



















































































