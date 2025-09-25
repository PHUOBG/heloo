# bài 1: ELEVATOR - Thang máy  https://thptchuyen.ntucoder.net/Problem/Details/7022
'''
n,k= map(int,input().split())
a=[ int(i) for i in input().split()]
a.sort(reverse=True)
res=(abs(a[0]-1))*2
for i in range(k,n,k):
    res+=(abs(a[i]-1))*2
print(res)
'''
# import math # Dùng hàm ceil để làm tròn lên
# n,k= map(int,input().split())
# a=[ int(i) for i in input().split()]
# a.sort(reverse=True)
# res = 0
# for i in range(math.ceil(n/k)): # i là số lần thang máy đi lên và đi xuống
#     res += (a[i*k]-1)*2 # i*k là để lấy chỉ số đầu tiên của lần đi tiếp theo của thang máy
# print(res)

# bài 2

# n= int(input())
# a=[ int (i) for i in input().split()]
# b=[ int (i) for i in input().split()]

# A={}
# B={}
# for i in range(n):
#     A[ a[i]]= abs(a[i])
#     B[ b[i]]= abs(b[i])
# def so(d):
#     x= list(d.items())
#     y= sorted( x, key=lambda x: x[1])
#     res= dict(y)
#     return res 
# A= so(A)
# B= so(B)


# res=1
# x=int(list(A.keys())[0])
# y= int(list(B.keys())[0])
# for i in range(1,n):
#     if  ( x> int(list(A.keys())[i])) and  ( y> int(list(A.keys())[i])) and (( x< int(list(B.keys())[i]))) and (( y< int(list(B.keys())[i]))) :
#         res+=1
#         x= int(list(A.keys())[i])
#         y= int(list(B.keys())[i])
#     else:
#         res+=0
# print(res)
'''
3
0 3 1
-3 5 -1
{0: 0, 1: 1, 3: 3}
{-1: 1, -3: 3, 5: 5}
'''
''''
n= int(input())
a=[ int (i) for i in input().split()]
b=[ int (i) for i in input().split()]
c=a+b
c.sort()
A={}
B={}
for i in range(n):
    A[ a[i]]= abs(a[i])
    B[ b[i]]= abs(b[i])

def so(d):
    x= list(d.items())
    y= sorted( x, key=lambda x: x[1])
    res= dict(y)
    return res 
A= so(A)
B= so(B)
dem = 0

for i in range(n):
    key_A = list(A.keys())[i]
    key_B = list(B.keys())[i]
    
    idx_A = c.index(key_A)
    idx_B = c.index(key_B)
    
    if idx_A > idx_B:
        if "ahihi" not in c[min(idx_B, idx_A):max(idx_B, idx_A)]:
            c[idx_B] = "ahihi"
            c[idx_A] = "ahihi"
            dem += 1
    else:
        if "ahihi" not in c[min(idx_A, idx_B):max(idx_A, idx_B)]:
            c[idx_A] = "ahihi"
            c[idx_B] = "ahihi"
            dem += 1

print(dem)
'''

'''
##################################AC#################
n = int(input())
a=[ int (i) for i in input().split()]
b=[ int (i) for i in input().split()]

t=[]
for i in range(n):
    t.append((a[i],"T"))
    t.append((b[i], "P"))
t.sort()
res=0
now="x"
for i in range(2*n):
    if  now== "x":
        now = t[i][1]
    elif now!= t[i][1]:
        res+=1
        now="x"
print(res)
        
'''
# bài 3: https://thptchuyen.ntucoder.net/Problem/Details/8543
'''
def chan(n,k):
    res=[2]*k
    s= 2*k
    i=0
    while ( s<n):
        res[i]+=2
        s+=2
        i+=1
    return res  
def le(n,k):
    res=[1]*k
    s=1*k
    i=0
    while (s<n):
        res[i]+=2
        s+=2
        i+=1
    return res      

n,k=map(int,input().split())
if n%2==0:
    x=chan(n,k)
    if (len(x)==k):
        print("YES")
        print(x)
    else:
        print("NO")
else:
    y= le(n,k)
    if (y==k ):
        print("YES")
        print(y)
    else:
        print("NO")
'''
'''
def chan(n, k):
    if n < 2 * k:
        return []
    res = [2] * k
    s = 2 * k
    if (n - s) % 2 == 0:
        res[0] += n - s
    else:
        return []
    return res

def le(n, k):
    if n < k:
        return []
    res = [1] * k
    s = k
    if (n - s) % 2 == 0:
        res[0] += n - s
    else:
        return []
    return res

n, k = map(int, input().split())

if n >= k:
    if n % 2 == 0:
        x = chan(n, k)
        if x and len(x) == k:
            print("YES")
            print(' '.join(map(str, x)))
        else:
            print("NO")
    else:
        y = le(n, k)
        if y and len(y) == k:
            print("YES")
            print(' '.join(map(str, y)))
        else:
            print("NO")
else:
    print("NO")
    '''

# bài 3:   https://thptchuyen.ntucoder.net/Problem/Details/8281 
'''
s= input()
x=s[::-1]
tong=len(s)
for i in range(len(s)//2):
    if s[i]!=x[i]:
        tong-=2
if tong== len(s):
    print(1)
else:
    print(tong)
    '''
    
# bài 4: https://thptchuyen.ntucoder.net/Problem/Details/7038
'''
t= int(input())
for i in range(t):
    s= input()
    dem=0
    for i in range(len(s)//2):
        if s[i]== s[-i-1]:
            dem+=2
    if dem!=0 and len(s)%2!=0:
        dem+=1 
    else:
        dem=1
    print(dem)'''