
# fi = open('bai4.inp', 'r')
# fo = open('bai4.out','w')

# import math as mt

 
# MAXN = 1000001
 
# ret = {}
# spf = [0 for i in range(MAXN)]

# def sieve():
#     spf[1] = 1
#     for i in range(2, MAXN):
#         spf[i] = i
 
#     for i in range(4, MAXN, 2):
#         spf[i] = 2
 
#     for i in range(3, mt.ceil(mt.sqrt(MAXN))):
#         if (spf[i] == i):
#             for j in range(i * i, MAXN, i):
#                 if (spf[j] == j):
#                     spf[j] = i

# def getFactorization(x):
#     while (x != 1):
#         if(spf[x] not in ret):
#            ret[spf[x]] = 0
#         ret[spf[x]]+=1
#         x = x // spf[x]

# n = int(fi.readline())
# sieve()
# for i in range(2,n+1):
#     getFactorization(i)

# for key, value in ret.items():
#     fo.writelines([str(key) + " ", str(value) + "\n"])

# fi.close()
# fo.close()


# n, k = map(int, input().split())
# a = []
# num = str(input())

# def can(n):
#     all(char == '9' for char in n)

# def oii(n):
#     return n[0] < '9' and all(char == '9' for char in n[1:])
# for i in num:
#     a.append(i)

# if(can(num)):
#    print(n); print(num)

# elif(oii(num)):
#    tmp = int(a[0]) + 1
#    for i in range(len(a)):
#        a[i] = 0

#    a[0] = tmp
#    for i in range(0, n-k):
#         a[i+k] = int(a[i])
    
#    print(n)
#    for i in a:
#     print(i, end = "")    
# else:
#     if((n-k) >= 1):
#         a[1] = int(a[1]) + 1

#     for i in range(0, n-k):
#         a[i+k] = int(a[i])
#     print(n)
#     for i in a:
#         print(i, end = "")  

# def can(n):
#     all(char == '9' for char in n)
# b = ""

# n, k = map(int,input().split())
# num = str(input())
# # print(num[0:k])
# if(can(num)):
#     for i in range(0,n+1):
#         print(1, end = "")

# else:

#     cnt = 0
#     tmp = str(int(num[0:k])+1)
#     while(len(b) < n - len(tmp)):
#         b += tmp
#         cnt += 1
#     for i in range(0,n - cnt*len(tmp)):
#         b += "0"

# print(b)    





















