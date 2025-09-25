n = int(input())

a = [[0 for _ in range(n+2)] for _ in range(n+2)]

for i in range(1, n + 1):
    b = [int (x) for x in input().split()]
    b.insert(0, 0)
    for j in range(1, i+1):
        a[i][j] = b[j]
        

dp = [[0 for _ in range(n+2)] for _ in range(n+2)]

dp[1][1] = a[1][1]

for i in range(1, n+1):
    for j in range(1, n+1):
        for z in range(1, n+1):
            dp[i][j] = max(dp[i-1][z] + a[i][j], dp[i][j])
res = 0 
for i in range(1, n+1):
    res = max(dp[n][i], res)

print(res)











