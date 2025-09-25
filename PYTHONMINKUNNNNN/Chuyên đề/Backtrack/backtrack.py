# quay lui thường liên quan đến bài toán cấu hình
# X = [0]*100 
# def Try(i):
#     for j in ( khả năng 1, khả năng m):
#         X[i] = j
#         if(i == n):
#             result()
#         else: Try(i+1)

# sinh xâu nhị phân độ dài k
# k = int(input())

# x = [0]*100

# def Try(i):
#     for j in range(0, 2):
#         x[i] = j
#         if(i == k):
#             for h in range(1, k+1):
#                 print(x[h], end = "")
#             print()
#         else:
#             Try(i+1)

# Try(1)

# Sinh tổ hợp
# n, k = map(int, input().split())

# x = [0]*(100)

# def Try(i):
#     for j in range(x[i-1] + 1, n-k+i+1):
#         x[i] = j
#         if(i == k):
#             for h in range(1, k+1):
#                 print(x[h], end = "")
#             print()
#         else:
#             Try(i+1) 

# Try(1)

# In tất cả hoán vị

# n = int(input())

# x = [0]*(11)
# used = [False]*(11)

# def Try(i):
#     for j in range(1, n+1):
#         if(used[j] == False):
#             x[i] = j
#             used[j] = True
#             if(i == n):
#                 for i in range(1, n+1):
#                     print(x[i], end = "")
#                 print()
#             else: Try(i+1)

#             used[j] = False

# Try(1)

# n, m = map(int, input().split())
# res = 100
# ok = False

# a = [int(z) for z in input().split()]

# def Try(sum, pos, i):
#     global ok
#     global res
#     if(sum == m):
#         ok = True
#         res = min(res, i - 1)
    
#     for j in range(pos, n):
#         if(sum + a[j] <= m):
#             Try(sum + a[j], j + 1, i + 1)

# Try(0, 0, 1)

# if(ok):
#     print(res)
# else:
#     print(-1)

# n, k = map(int, input().split())

# a = [int(x) for x in input().split()]

# def Try(s, sum, pos):

#     if( sum == k ):
#         s = s[:-1]
#         print("[", s ,"]")
#         return
    
#     for j in range(pos, n):
#         if(sum + a[j] <= k):
#             Try(s + str(a[j]) + " ", sum + a[j], j + 1)
    
# Try("", 0, 0)


# n <= 50 


# N <= 10

# n, m = map(int, input().split())

# w = [0]*(100) ; v = [0]*(100)
# res = 0
# tmp = 0
# chi_so = ""

# for i in range(1, n+1):
#     w1, v1 = map(int, input().split())
#     w[i] = w1; v[i] = v1

# def Try(s, W, value, pos):
#     global res; global tmp; global chi_so

#     if(W <= m):
#         if(value > res):
#             res = value
#             tmp = W 
#             chi_so = s
    
#     for j in range(pos, n+1):
#         if(W + w[j] <= m):
#             Try(s + str(j) + " ", W + w[j], value + v[j], j + 1)

# Try("", 0, 0, 1)
# print(res)
# print(tmp)
# print(chi_so)



        

            














    




    




























    




