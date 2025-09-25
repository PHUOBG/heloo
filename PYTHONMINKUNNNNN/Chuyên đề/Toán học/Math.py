# Vấn đề số học Số nguyên tố ( sàng, phân tích thừa số nt )
# ước số ( sàng tổng ước, đếm ước = pt thừa số nt )

# số chính phương, UCLN, BCNN
# tổ hợp, cấp số cộng - cs nhân



# Bắc Giang 2021-2022


# nếu như bài cho nhiều số và bắt kiểm tra một đk cố định thì
# nghĩ tới sàng 

# mảng C - C[x] là tổng ước của x 
N = 1000001
C = (N + 1)*[1]

for i in range(2, int(N**(1/2)) + 1):
    for j in range(i*i, N + 1, i):
        C[j] += i
        if(i*i != j):
            C[j] += j//i 

n = int(input())
a = [int(x) for x in input().split()]

for k in a:
    if(C[k] >= 2*k):
        print(1)
    else:
        print(0)

# tổng cấp số cộng
# S = n(u1 + un)/2

# tổng cấp số nhân
# S = u1*(q^2 - 1) / (q - 1)

# Bình Phước 2022-2023 

# A, B, C = map(int,input().split())

# q = B//C - (A-1)//C

# print(B - A + 1 - q)

# Bình thuận 2021 - 2022

#######################################################
# Buổi 2:

# n, k = map(int, input().split())

# a = [int(x) for x in input().split()]

# res = 2001; start = 0

# sum = 0 
# l = 0

# for r in range(0, n):
#     sum += a[r]
#     while(sum > k):
#         sum -= a[l]
#         l += 1

#     if(res > (r-l+1)):
#         res = r-l+1
#         start = l+1

# print(res, start)

########################################################

# Đắk lak (2022-2023)

# def check(n):
#     for i in range(2, int(n**(1/2))):
#         if(n % i == 0):
#             return False
#     return True

# # dp[i][s] số lượng lớn nhất để tạo tổng bằng s tính tới i

# dp = [-1000]*(1005)
# dp[0] = 0

# n = int(input())

# a = []
 
# for i in range(2, n+1):
#     if(check(i)):
#         a.append(i)

# for x in a:
#     for s in range(1005, x-1, -1):
#         for k in range(1,3):
#             if(s >= k*x):
#                 dp[s] = max(dp[s], dp[s - k*x] + k)

# print(dp[n])

###########################################################

# phân tích thừa số nguyên tố

# phân tích thừa số nguyên tố O(n * căn(n))

# n = int(input())

# a = [int(x) for x in input().split()]

# p = [0]*(300001)
# def pt(x):
#     for i in range(2, int(x**(1/2)) + 1):
#         while(x % i == 0):
#             p[i] += 1
#             x //= i
#     if(x > 1): p[x] += 1

# for x in a:
#     pt(x)
# ans = 1

# for j in p:
#     ans *= (j + 1) % 123456789 

# phân tích thừa số nguyên tố = sàng nguyên tố 

# k = [0]*(300001)
# p = [True] * (300001)

# s = [0] * (300001) # s[i] ước nguyên tố nhỏ nhất của i

# pi = 2
# while(pi*pi <= 300001):
#     if(p[pi] == True):
#         for i in range(pi*pi, 300001, pi):
#             p[i] = False
#             if(s[i] == 0):
#                 s[i] = pi

#     pi += 1

# for x in a:
#     while(x > 1):
#         k[s[x]] += 1
#         x //= s[x]
# res = 1

# for z in k:
#     res *= (z+1)%123456789 
    
########################################################
# p = [True] * (1000000)

# f = [0]*(1000000)

# pi = 2

# while(pi*pi <= 1000000):
#     if(p[pi] == True):
#         for i in range(pi*pi, 1000000, pi):
#             p[i] = False
#     pi += 1

# for i in range(2, 1000000):
#     if(p[i]):
#         f[i] = f[i-1] + 1
#     else:
#         f[i] = f[i-1]

# a, b = map(int, input().split())

# l = int(a**(1/2)); r = int(b**(1/2))

# print(f[r] - f[l-1])

###########################################################

# Nghệ An (2021-2022)




            

































        


























