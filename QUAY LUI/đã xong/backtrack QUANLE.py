# LÝ THUYẾT 
# quay lui thường liên quan đến bài toán cấu hình

# X = [0]*100 
# def Try(i):
#     for j in ( khả năng 1, khả năng m):
#         X[i] = j
#         if(i == n):
#             result()
#         else: Try(i+1)

# BÀI TẬP



# sinh xâu nhị phân độ dài k
# k = int(input())

# x = [0]*100

# def Try(i):
#     for j in range(0, 2):
#         x[i] = j
#         if(i == k):
#             for h in range(1, k+1):
#                 print(x[h], end = "")
#             print()
#         else:
#             Try(i+1)

# Try(1)

# Sinh tổ hợp
# n, k = map(int, input().split())

# x = [0]*(100)

# def Try(i):
#     for j in range(x[i-1] + 1, n-k+i+1):
#         x[i] = j
#         if(i == k):
#             for h in range(1, k+1):
#                 print(x[h], end = "")
#             print()
#         else:
#             Try(i+1) 

# Try(1)

# CÁCH 2:

# def to_hop(l,k):
#     if k==0:
#         ketqua.append(b.copy())
#     else:
#         for i in range(l,len(a)):
#             b.append(a[i])
#             to_hop(i+1,k-1)
#             b.pop()
# ketqua=[]
# b=[]
# a=[1,2,3]
# k=2
# to_hop(0,2)
# print(ketqua)




# In tất cả hoán vị

# n = int(input())

# x = [0]*(11)
# used = [False]*(11)

# def Try(i):
#     for j in range(1, n+1):
#         if(used[j] == False):
#             x[i] = j
#             used[j] = True
#             if(i == n):
#                 for i in range(1, n+1):
#                     print(x[i], end = "")
#                 print()
#             else: Try(i+1)

#             used[j] = False

# Try(1)



'''def check(i,k):
    for _ in range(k):
        if a[_]==i:
            return False
    return True

def hoan_vi(k):
    if k==n:
        print(a)
    else:
        for i in range(n):
            if check(i,k):
                a[k]=i
                hoan_vi(k+1)
n=2
a=[0,0]
hoan_vi(0)
        
'''




#  BÀI TẬP
# bài 1:
# cách 1:
'''
def to_hop(l,k):
    global dem
    if k==0:
        if sum(b.copy())==s:
            dem+=1
    else:
        for i in range(l,n):
            b.append(a[i])
            to_hop(i+1,k-1)
            b.pop()
            
n,k,s=map(int,input().split())
dem=0
b=[]
a=list(range(1,n+1))
to_hop(0,k)
print(dem)

                
'''
# cách 2:

# n,k,s=map(int,input().split())
# x=[0]*(100)

# dap_an=0
# def Try(i,start,su):
#     global dap_an
#     for j in range(start,n+1):
#         x[i]=j
#         if (i==k):
#             if su+j==s:
#                 dap_an+=1
#         else:
#             Try(i+1,j+1,su+j)
# Try(1,1,0)
# print(dap_an)




# bài ATM
# n, m = map(int, input().split())
# x = [0]*(31)
# res = 100
# ok = False

# a = [int(z) for z in input().split()]

# def Try(sum, pos, i):
#     global ok
#     global res
#     if(sum == m):
#         ok = True
#         res = min(res, i )
    
#     for j in range(pos, n):
#         if(sum + a[j] <= m):
#             Try(sum + a[j], j + 1, i + 1)

# Try(0, 0, 1)

# if(ok):
#     print(res)
# else:
#     print(-1)

# chọn hành lý

# n, m = map(int, input().split())

# w = [0]*(100) ; v = [0]*(100)
# res = 0
# tmp = 0
# chi_so = ""

# for i in range(1, n+1):
#     w1, v1 = map(int, input().split())
#     w[i] = w1; v[i] = v1

# def Try(s, W, value, pos):
#     global res; global tmp; global chi_so

#     if(W <= m):
#         if(value > res):
#             res = value
#             tmp = W 
#             chi_so = s
    
#     for j in range(pos, n+1):
#         if(W + w[j] <= m):
#             Try(s + str(j) + " ", W + w[j], value + v[j], j + 1)

# Try("", 0, 0, 1)
# print(res)
# print(tmp)
# print(chi_so)

# dãy con tăng dần

# n=int(input())
# a=[int(z) for z in input().split()]
# ket_qua=[]
# x=[0]*(23)

# def Try(chi_so,start):
#     if chi_so>=3:
#         s=''
#         for j in range(1,chi_so):
#             s+=str(x[j])+' '
#         ket_qua.append(s)
#     for i in range(start,n):
#         if a[i]>x[chi_so-1]:
#             x[chi_so]=a[i]
#             Try(chi_so+1,start+1)
# Try(1,0)
# for i in ket_qua:
#     print(i)


# dãy con tăng dần
''' input:
7
4 8 6 7 3 5 2
'''
# n=int(input())
# a=[int(i) for i in input().split()]
# ket_qua=[]
# def Try(start,in_ra,)
## lỗi thuật toán









# CONTEST CODE PHÓT


# BAI 1:
# Hoán vị của dãy a


# n=int(input())
# a=list(range(1,n+1))
# b=[0]*(n)
# def check(i,k):
#     for _ in range(k):
#         if b[_]==a[i]:
#             return False
#     return True          
# def Try(k):
#     if k==n:
#         print(''.join(map(str,b)))
#     else:
#         for i in range(n):
#             if check(i,k):
#                 b[k]=a[i]
#                 Try(k+1)
# Try(0)


# BAI 2:
# n,s=map(int,input().split())
# a=[int(i) for i in input().split()]
# while (n>20) and (0>s>1000):
#     n,s=map(int,input().split())
# dem=0
# def Try(start,tong):
#     global dem
#     if tong==s:
#         dem+=1
#     for i in range(start,n):
#         if tong+a[i]<=s:
#             Try(i+1,tong+a[i])
# Try(0,0)
# print(dem)

# BAI 3
# n=int(input())
# res=[]
# def Try(s,l,r):
#     if len(s)==2*n:
#         res.append(s)
#         return
#     if l<n:
#         Try(s+ '(', l+1, r)
#     if r<l:
#         Try(s+')',l,r+1)
# Try('',0,0)
# print(len(res))
# for i in res:
#     print(i)

# BAI 4
# n=int(input())
# dem=0
# def thap_ha_noi(n,dau,giua,cuoi):
#     global dem
#     if n==1:
#         print( dau,'',cuoi)
#         dem+=1
#         return 
#     else:
#         thap_ha_noi(n-1,dau,cuoi,giua)
#         print(dau,'',cuoi)
#         dem+=1
#         thap_ha_noi(n-1,giua,dau,cuoi)

# thap_ha_noi(n,'1','2','3')
# print(dem)

# BAI 5

# a,n,mod=map(int,input().split())

# s=0

# for i in range(n+1):
#     s+=a**i
# print(s%mod)




















    




