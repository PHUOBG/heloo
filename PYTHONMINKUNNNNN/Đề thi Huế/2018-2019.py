# n = 0; m = 0 
# d = []; v = []

# def E(line, q):
#     for x in line:
#         q.append(int(x))

# with open('file.inp', 'r') as f:
    
#     k = f.readline().split()
#     n = int(k[0]); m = int(k[1])
    
#     line = f.readline().split()
#     E(line, d)
#     line2 = f.readline().split()
#     E(line2, v)

# print(d); print(v)


# n = int(input())
# a = [int(x) for x in input().split()]
# s = sum(a); m = s//2


# dp = [[0 for _ in range(20001)] for _ in range(200)]

# kq = []
# d = {}

# for i in range(n):
#     d[i] = 0


# for i in range(n):
#     for j in range(1, m+1):
#         if(j >= a[i]):
#             dp[i][j] = max(dp[i-1][j], dp[i-1][j-a[i]] + a[i])
#         else:
#             dp[i][j] = dp[i-1][j]

# print(s - 2*dp[n-1][m])

# x = n - 1; y = m

# while(x >= 0 and y > 0):
#     if(dp[x][y] == dp[x-1][y]):
#         x -= 1
#     else:
#         kq.insert(0, a[x]); d[x] = 1
#         y -= a[x]
#         x -= 1

# for i in range(n):
#     if(d[i] == 1):
#         continue
#     else:
#         print(a[i], end = ' ')

# print()

# for x in kq:
#     print(x, end = ' ')






    










        


