# Đường đi trên lưới
m, n = map(int, input().split()) 
a = [[0 for _ in range(n+2)] for _ in range(m+2)]

for i in range(1, m+1):
    b = [int(x) for x in input().split()]
    b.insert(0,0)
    for j in range(1, n+1):
        a[i][j] = b[j]

dp = [[0 for _ in range(n+2)] for _ in range(m+2)]


for i in range(1, n+1):
    dp[1][i] = a[1][i]

for i in range(2, m+1):
    for j in range(1, n+1):
        dp[i][j] = max(dp[i-1][j], max(dp[i-1][j-1], dp[i-1][j+1])) + a[i][j]

res = 0
for i in range(1, n+1):
    res = max(res, dp[m][i])

print(res)








