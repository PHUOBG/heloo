# PTIT014G
k = int(input())
res = 0
def Try(start, cursum, x, n, cnt, a):
    if(cnt == n):
        res = max(res, cursum)
        return 
    
    for i in range(start, n):
        if(x[i] == 0):
            s = 1000000; tmp = 0
            for j in range(n):
                if(s > a[i][j] and x[j] == 0):
                    s = a[i][j]
                    tmp = j
            
            x[i] = 1
            x[tmp] = 1

            Try(0, cursum + s, x, n, cnt+1, a)


for i in range(k):
    n = int(input())
    a = []
    for i in range(1, n+1):
        l = [int(x) for x in input().split()]
        a.append(l)
    x = [0]*(1000000)
    Try(0, 0, x, n, 0, a)
    print(res)
    



