# counting sort

# n <= 10^5; a <= 10^9 O(n*log(n)) 
# n <= 10^6; a < 10^6 

# counting sort  O(n)


n , h = map(int, input().split())

a = [int(x) for x in input().split()]
f = [0]*(5*100001)
f2 = [0]*(5*100001)

# f[i] số cái dưới >= i; f2[i] số cái trên >= i 
for i in range(0, n):
    if(i % 2 == 0):
        f2[a[i]]+=1
    else:
        f[a[i]]+=1

# i từ 0 -> h-1
for i in range(h, 0,-1):
    f[i] += f[i+1]
    f2[i] += f2[i+1]

res = n+1; cnt = 0
for i in range(1, h+1):
    tmp = f[i] + f2[h-i+1]
    if(tmp == res):
        cnt+=1
    else:
        res = min(res, tmp)
        cnt = 1

print(res, cnt)






















         















                 



