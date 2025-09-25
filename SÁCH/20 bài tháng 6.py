# Chia mảng
'''
def check(a):
    s= sum(a)
    if (s%2==1):
        return 0
    t=0
    for i in range(n):
        t+=a[i]
        if t*2==s:
            return (i+1)
    return 0
n=int (input())
a= [ int (i) for i in input().split()]
print(check(a))
'''
# Tổng đoạn con
'''
n,k= map(int,input().split())
a= [ int (i) for i in input().split()]
x=0
y=n
for i in range(n):
    s=0
    for j in range(i,n):
        s+= a[j]
        if ( s==k) and (y>j-i+1 ):
            y= j-i+1
            x=i+1
            break
if (x==0):
    print(0)
else:
    print(x,y)
    '''
# Trò chơi
'''
n= int(input())
a=[ int(i) for i in input().split()]
b=[ int (i) for i in input().split()]

a.sort()
b.sort()

l=0
r=n-1
res=1000000000
while (l<n and r>=0):
    res= min(res, abs(a[l]+b[r]))
    if (res==0):
        break
    if (a[l]+a[r]>0):
        l+=1
    else:
        r-=1
print(res)
'''
# đếm dãy con
