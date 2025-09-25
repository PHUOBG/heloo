# n, x = map(int, input().split())


# c = [int(x) for x in input().split()]

# dp = [0]*(100005)

# dp[0] = 1

# for i in range(1, x+1):
#     for j in range(n):
#         if(i >= c[j]):
#             dp[i] += dp[i - c[j]]
#             dp[i] %= 1000000007

# print(dp[x])

# n, x = map(int, input().split())
# c = [int(x) for x in input().split()]

# dp = [0]*(100005)

# dp[0] = 1

# for i in range(n):
#     for j in range(1, x+1):
#         if(j >= c[i]):
#             dp[j] += dp[j - c[i]]
#             dp[j] %= 1000000007

# print(dp[x])













