# n, q = map(int, input().split())
# a = [int(x) for x in input().split()]
# f = [0]*(n+1)
# for i in range(n):
#     f[i+1] = f[i] + a[i]

# prime = [True for i in range (1000001)]
# prime[1] = False


# # O(n*log(n))
# p = 2

# while(p*p <= 1000001):
#     if(prime[p] == True):
#         for i in range(p*p, 1000001, p):
#             prime[i]  = False
        
#     p += 1

# for i in range(1, 1000001):
#     if(prime[i]):
#         f[i] = f[i-1] + 1
#     else:
#         f[i] = f[i-1]

# t = int(input())
# while(t > 0):
#     x, y = map(int, input().split())
#     print(f[y] - f[x-1])
#     t-=1


# mảng hiệu
# với những bài yêu cầu cập nhập mảng nhiều lần, và bắt in ra kết quả 1 lần

# vừa thay đổi nhiều, vừa in ra nhiều (segment tree và fenwich tree)

# thay đổi ( cập nhập  ) trong O(1) và hồi sinh trong O(n)

# d[i] = a[i] - a[i-1]
# tăng hoặc giảm đoạn [L,R] đi x đơn vị  d[L] += x và d[R+1] -= x

# hồi sinh a[i] = d[i] + a[i-1]


n = int(input())
a = [int(i) for i in input().split()]
x = [int(i) for i in input().split()]

minn = 101; res = 0

for i in range(n-1):
    minn = min(x[i], minn)
    res += (a[i]*minn)

print(res)

























    






























