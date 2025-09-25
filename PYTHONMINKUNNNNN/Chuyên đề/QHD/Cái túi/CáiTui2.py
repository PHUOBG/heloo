# Cái túi 2
# Kapsack2

# Trọng lượng rất lớn > 10^6 
# V[i] khá nhỏ tầm 10^5 hoặc 10^3

# khác với cái túi 1 : cái túi 1 thì trọng lượng
# thường 10^6

n, W = map(int, input().split())

w = []
v = []

w.insert(0,0); v.insert(0,0)

for i in range(n):
    w1, v1 = map(int, input().split())
    w.append(w1); v.append(v1)

dp = [[0 for _ in range(100001)] for _ in range(101)] # cân nặng nhỏ nhất để thu đc giá trị j

for i in range(1, 100001):

    dp[0][i] = 1000000005

for i in range(1,n+1):
    for j in range(1, 1001):
        if(j >= v[i]):
            dp[i][j] = min(dp[i-1][j], dp[i-1][j - v[i]] + w[i])
        else:
            dp[i][j] = dp[i-1][j]

res = 0 
for i in range(0, 1001):
    # dp[n-1][i]
    if(dp[n][i] <= W):
        res = max(res, i)

print(res) # giá trị lớn nhất

# print(dp[n-1][res]) # cân nặng

# chi_so = []

# i = n-1; j = res

# while(i >= 0 and j > 0):
#     if(dp[i][j] == dp[i-1][j]):
#         i-=1
#     else:
#         chi_so.append(i)
#         j -= v[i]
#         i-=1

# print(chi_so)


































