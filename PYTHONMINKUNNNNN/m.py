# cách 1
# x = input()
# b = len(x)
# z = ""
# for i in range(b):
#     z += "1"   # join()

# for i in range(1,11):
#     n = int(z)*i
#     if(i == 10):
#         print(n - int(x) + 1)  
#         break
#     if(n > int(x)):
#         print(n - int(x))
#         break

# cách 2
# x = input()
# z = x[0]*len(x)

# if(int(z) > int(x)):
#     print(int(z) - int(x))
# else:
#     if(z[0] < "9"):
#         z = z.replace(z[0], chr(ord(z[0]) + 1)) 
#         print(int(z) - int(x))
#     else:
#         print('1' * (len(z)-1), end = "")
#         print("2", end = "")


# target = int(input())
# nums = [int(x) for x in input().split()]
# D = {}

# def OK(target, nums, D):
#    for i in range(len(nums)):
#         num = nums[i]
#         if((target - num) in D):
#             return(D[target - num], i)
    
#         D[num] = i

# print(OK(target, nums, D))

# s = int(input()) 
# b = int(input())

# s, b, c = map(int, input().split())

# print(b+s)


#----------- Độ phức tạp - buổi thêm

# f(x) <= M.g(x)
# f(x) = O(g(x))
# x -> oo

# độ phức tạp
# /số lượng phép toán/
# n càng lớn thì chạy càng chập ( độ dốc càng tăng )
# Câu trả lời phụ thuộc vào các yếu tố như input, 
# ngôn ngữ lập trình và thời gian chạy, kỹ năng code, trình biên dịch, hệ điều hành và phần cứng.

# Chúng ta thường muốn lý giải về thời gian thực hiện theo cách chỉ phụ thuộc vào thuật toán và input của nó.
# Điều này có thể thực hiện được bằng cách chọn một phép toán cơ bản mà thuật toán thực hiện lặp đi lặp lại 
# và ta sẽ có độ phức tạp thời gian T (n) là số lượng các phép toán như vậy mà thuật toán thực hiện với một mảng có độ dài n.

# Big O notation (Big O-n) - đại số tuyến tính - ký hiệu 
# toán học mô tả giới hạn hoặc là trường hợp xấu nhất của thuật toán
# độ phức tạp /thời gian/ thuật toán, dựa vào kích thước đầu vào
# cụ thể là hiệu suất khi thay đổi kích thước đầu vào


# big O n : độ phức tạp thời gian 

# 1 giây O(5*10^7) - O(10^8)


# O(n) - tuyến tính - linear

# input càng lớn thì đồ thị càng dốc
# O(n^2)

#ví dụ 
# for i in range(n): O(n) n = 10^8 => TLE
# for i in range(n**2): và for i in range(n):     O(n^2)
#                             for j in range(n);

# O(2*n) -> O(n)
# for i in range(n):
# for j in range(n):

# def Hoc():
#    n = int(input())
#    i = 0
#    for k in range(n): # O(n)
#       # Constant time code
#       # O(100) -> O(1)
#       i += 1 # O(1)
#       i += 3
#       i += 4
#       i += 4
#       i += 5

# max(a,b) O(1)      a,b = b,a

# import math
# def nt(l):
#     # O(căn l)
#     for i in range(2, l**(1/2)):
#         if(l % i == 0):
#             return False
#     return True


# n = int(input()) 
# m = int(input())
# s = 0
# # O(n)
# for i in range(n):
#     # Constant time code
#     if(nt(i)): # O(căn i)
#         print(i)
#     s += i # O(1)

# # Th i1 thì O(căn i1)
# # Th i2 thì O(căni2)
# # .....
# # Th in thì O(cănin)
# # O(căni1 + căni2 + ... + cănin) * O(n)

# # n -> oo thì i -> oo

# # O(n**2)


# O(n^3 + 2*n^2 + 4) => O(n^3)

    
# for i in range(5*n + 3) # O(n)
# for i in range(10*n/2) # O(n)

# O(n) và O(n/2) -> O(n)

# i = 0
# while(i < n): # O(n)
#     i++

#  n = 10 -> O(10); n = 100 -> O(100)   O(1)
#  với O(n) khi thay đổi kích thước đầu vào gấp 10 lần
#  cái trước thời gian chạy của nó chậm tối đa 1*10 lần


# for j in range(n**2): #O(n^2)

#  10 -> O(100); 20 -> O(400)

#  với O(n^2) khi kích thước đầu vào tăng lên gấp 2 lần
#  cái trước thì thời gian chạy của nó chậm gấp tối đa 2^2 lần


#  với O(n) thì thời gian chậm gấp tối đa n2/n1, với O(n^2) thì chậm 
#  gấp tối đa n2^2/n1^2


#  với O() lớn hơn thì thời gian sẽ tăng nhanh hơn

#  O(n.m)
# for z in range(n):
#     for k in range(m):


# # độ phức O(n!)

# # n <= 10 thì độ phức tạp có thể sử dụng O(n!), O(n^7), O(n^6)
# # n <= 20 thì .......................... O(2^n), O(n^5)
# # n <= 80 : O(n^4)
# # n <= 400 : O(n^3)
# # n < 10000 : O(n^2)  một số bài toán liên quan mảng 2D
# # n < 10^5 : O(n*căn(n)),
# # n < 10^6 : O(n.log(n)), O(căn3(n)) - O(n^1/3)
#  n < 10^9 : O(n)
# # n <= 10^12 : O(căn(n))
# # n <= 10^14 : O(log^2(n)), O(log(n))
# # n <= 10^18 : O(log(n)), O(1)



# fi = open('bai4.inp')
# fo = open('bai4.out','w')
# n , k = list(map(int,fi.readline().split()))
# lst = list(map(int,fi.readline().split()))
# sum_ = 0
# lst1 = []
# i = 0
# j = 0
# while i < len(lst) :
#     sum_ = sum_ + lst[i]
#     i = i + 1
#     if sum_ >= k:
#         lst1.append(len(lst[ j : i ]))
#         j = j + 1
#         i = j 
#         sum_ = 0

# fo.write(str(min(lst1)))
# fo.close()
# fi.close()




# hoán vị thần kỳ
# n, k = map(int, input().split())

# if(k == 0):
#     for i in range(1,n+1):
#       print(i , end = " ")

# else:
#    if(n % (2*k) != 0):
#       print(-1)
#    else:
#       for i in range(1,n + 1):
#          if(int((i-1)/k) % 2 == 0):
#             print(i + k, end = " ")
#          else:
#             print(i - k, end = " ")


   
# n = int(input())
# if(n == 1):
#    print(1)
# elif(n == 2):
#    print(3)
# elif(n == 3):
#    print(7)    
# else:
#     # bắt đầu từ 9
    
#     z = 9 + 2*(n-4) + 2*((n-3)//4)
#     print(z)

# Số siêu lẻ
# a = [0,1,3,5,7,9]
# n = int(input())
# sum = 0; k = 0
# ans = ""

# for i in range(1, 26, 2): O(1)
#     sum += pow(5,i)
#     if(sum > n):
#       k = i
#       break
    
# for i in range(1, k, 2):  O(1)
#    n -= pow(5,i)

# while(k > 0):   O(1)
#     i = 0
#     while(n > 0):         O(n/(5^k))
#       n -= pow(5, k-1)
#       i += 1
#     n += pow(5, k-1)
#     ans += str(a[i])
#     k -= 1

# print(ans)

# 2^n


# Fn = ((căn5 + 1)/2)^n / căn 5
# O(log2(n))
# import math 

# n = int(input())
# phi = (1 + math.sqrt(5)) / 2
# for i in range(1,n+1): # O(n)
#    print(round(pow(phi,i) / math.sqrt(5)), end = ' ')


# a, b = 0, 1
# for i in range(n): #O(n)
#     print(b, end=' ')
#     a, b = b, a + b

# n = int(input())
# f = [1,1]
# for i in range(2, n):
#    f.append(f[i-1] + f[i-2])

# for x in f:
#    print(x, end = ' ')


# def dio(n):
#     if(n == 1 or n == 2): return 1    
#     return (dio(n-1) + dio(n-2))

# # ghi nhớ

# n = int(input())
# f = [1,1]
# for i in range(2, n):
#    f.append(f[i-1] + f[i-2])











    
        


    

    

































    


















    












 





