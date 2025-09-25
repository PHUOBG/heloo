# tìm kiếm nhị phân // thuật toán tìm kiếm - áp dụng cho mảng sắp xếp

# a = [ int(x) for x in input().split()]

# a.sort() # O(N*log(N))

# tknp O(log(n))


# def B(a, x):
#     l = 0
#     r = len(a) - 1
#     while(l <= r):
#         mid = (l+r)//2
#         if(a[mid] == x):
#             return mid 
#         elif(a[mid] < x):
#             l = mid+1
#         else:
#             r = mid-1

# print(B(a,7))

# lower bound và upper bound  
    
# lower bound : phần tử đầu tiên >= x


# def lower_bound(a, x):
#     l = 0
#     r = len(a) - 1
#     ai = -1
#     while(l <= r):
#         mid = (l+r)//2
#         if(a[mid] >= x):
#             ai = mid
#             r = mid - 1
#         else: # a[mid] < x
#             l = mid+1
#     return ai

# print(lower_bound(a, 4))


# def upper_bound(a, x):
#     l = 0
#     r = len(a) - 1
#     ai = -1
#     while(l <= r):
#         mid = (l+r)//2
#         if(a[mid] > x):
#             ai = mid
#             r = mid-1
#         else: # a[mid] < x
#             l = mid+1
#     return ai

# dct = {}
# b = [1,2,3,4,8]
# a = [2,3,1,4,5]

# for i in b:
#     dct[i] = 1

# cnt = 0
# for j in a: # O(len(a))
#     if(j in dct.keys()): # 1 2 3 4 8 
#         cnt+=1

# # O(len(b)) + O(len(a)*len(b)) => O(len(a)*len(b))  10^10 
# print(cnt)

# count - O(n) n : size của mảng 

# O(log(n))
# def binary_search(arr, n, x):
#     r = n-1  # Index of the last element
#     l = 0  # Index of the first element
#     while l <= r:
#         mid = int((l+r) >> 1)

#         # If arr[mid] is equal to x, return the index and exit.
#         if arr[mid] == x:
#             return mid

#         # If arr[mid] is greater than x, update the right index.
#         if arr[mid] > x:
#             r = mid - 1
#         # If arr[mid] is less than x, update the left index.
#         if arr[mid] < x:
#             l = mid + 1

#     # If not found
#     return -1


# n, k = map(int, input().split())
# a = [int(x) for x in input().split()]
# a.sort()
# res = 0
# for i in range(0, n):
#     tmp = a[i] - k
#     if binary_search(a, n, tmp) != -1:
#         res += 1

# print(res)

# set là một cấu trúc dữ liệu giống mảng nma đc sắp xếp sẵn 
#  if i in set_name   O(log(n)) - i ko ở trong set -> O(n)

# cho dãy a và b , đếm xem có bao phần tử của a xuất hiện trong b
# set b 


# O(log(n))
# def B(a, x):
#     if x in a: # O(log(n))
#         return True
#     return False

# n, k = map(int, input().split())
# a = set(map(int, input().split()))
# cnt = 0
# check = False # biến 
# for i in a:
#     if(B(a, i+k)):
#         print(i, i+k)
#         check = True
#         break

# if(check == False):
#     print(-1)

# append() : list
# add() : set
# n, x = map(int, input().split())
# a = list(map(int, input().split()))
# a.append(-1e9)
# sorted(a)

# ans = 0

# def BNS(h, i):
#     l = i
#     r = n - 1
#     res = 0
#     while(l <= r):
#         mid = (l+r)//2
#         if(a[mid] <= h):
#             res = mid
#             l = mid+1
#         elif(a[mid] > h):
#             r = mid-1
        
#     return res

# maxx = 0

# for i in range(n):
#     ans = max(ans, a[BNS(x - ans, i)] + a[i])

# print(ans)


# prefix sum 

# p[i] = p[i-1] + a[i]
# sum [l,r] = p[r] - p[l-1]

# cập nhập trong O(n) và sử dụng trong O(1)


# một bài toán yêu cầu tìm kiếm giá trị trên đoạn thỏa mãn 1 điều kiện nào đó
# cực trị trong đoạn [1 -> max(dãy n)]    k đoạn x khi cắt 11


a = 100001*[0]
n, k = map(int, input().split())
ma = 0
for i in range(1,n+1):
    a[i] = int(input())
    ma = max(ma, a[i])

def Check(x):
    cnt = 0
    for i in range(1, n+1):
        cnt += a[i]//x
    return cnt >= k # true / false

l = 1; r = ma
while(l <= r):
    mid = (l+r)//2
    if(Check(mid)):
        l = mid + 1
    else:
        r = mid - 1
   
print(l - 1)
    

























    







    







































