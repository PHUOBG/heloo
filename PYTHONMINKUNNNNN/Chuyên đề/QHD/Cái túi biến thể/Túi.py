# Kéo co 
# n = int(input())

# a = [int(x) for x in input().split()]

# a.insert(0, 0)

# m = sum(a)//2

# f = [[0 for _ in range(505)] for _ in range(105)]

# res = -1000000000

# for i in range(1, n+1):
#     for j in range(1, m+1):
#         if(j >= a[i] and f[i-1][j-a[i]] != 0 or j == a[i]):
#             f[i][j] = f[i-1][j-a[i]] + 1
#             if(n - 2*f[i][j] <= 1):
#                 res = max(res, j)
#         else:
#             f[i][j] = f[i-1][j]

# print(min(res, sum(a) - res), max(res, sum(a) - res))


# Trọng lượng
# a = []
# n = int(input())

# for i in range(n):
#     t = [int(x) for x in input().split()]
#     a.append(t)

# a.sort( key = lambda x : x[1])

# f = [[0 for _ in range(1005)] for _ in range(10005)]

# res = 0

# for i in range(n):
#     f[i][0] = max(a[i][0], f[i-1][0])
#     for j in range(1, a[i][1] + 1):
#         f[i][j] = max(f[i-1][j], f[i-1][j-1] + a[i][0])
#         res = max(res, f[i][j])
    
#     res = max(res, f[i][0])

# print(res)











        



