# Bài 1 

# Viên gạch có 4 trạng thái

# + chấm trái
# + chấm phải 
# + chấm giữa
# + không có chấm

# l = []; r = []; k = []

# n = 0

# with open('file.inp', 'r') as f:
#     n = int(f.readline().strip())

#     for line in f:
#         s = str(line.strip())
#         if(s[0] == '.' and s[2] != '.'):
#             su = 0
#             for i in range(0, 3):
#                 if(s[i] != '.'):
#                     su += int(s[i])
#             l.append(su)
        
#         elif(s[0] != '.' and s[1] == '.' and s[2] != '.'):
#             if(s[0] > s[2]):
#                 l.append(int(s[0]))
#             else:
#                 r.append(int(s[2]))
            
        
#         elif(s[0] != '.' and s[1] != '.' and s[2] != '.'):

#             k.append(int(s[0]) + int(s[1]) + int(s[2]))
        
#         elif(s[2] == '.' and s[0] != '.'):
             
#             su = 0
#             for i in range(0, 3):
#                 if(s[i] != '.'):
#                     su += int(s[i])
#             r.append(su)
        
    

# with open('file.out', 'w') as fo:
#     if(len(k) != 0):
#         fo.write(str(max(l) + sum(k) + max(r)))
#     else:
#         if(len(l) != 0 and len(r) != 0):
#             fo.write(str(max(l) + max(r)))
#         elif(len(l) == 0):
#             fo.write(str(max(r)))
#         elif(len(r) == 0):
#             fo.write(str(max(l)))


# bài 2

# không hiểu đề


# Bài 3: phương pháp giải : Balo

# 30 12 5
# 25 6
# 15 2
# 14 3
# 30 6
# 5 2

#Cái túi chia làm 3 loại 
# Ở bài này chỉ lấy 1 lần a[i] và ko tính hoán vị

# V = []; L = []

# V.insert(0, 0); L.insert(0,0)

# C, K, n = map(int, input().split())

# dp = [[0 for _ in range(10001)] for _ in range(10001)]
# # dp[i][j] là giá trị lớn nhất mà cái túi nhận được
# # xét đến nghề i với cân nặng j

# for i in range(1,n+1):
#     w, v = map(int, input().split())
#     V.append(w); L.append(v)

# for i in range(1,n+1):
#     for j in range(1, C + 1):
#        if(j >= V[i]):
#            dp[i][j] = max(dp[i-1][j], dp[i-1][j - V[i]] + L[i])
#        else:
#            dp[i][j] = dp[i-1][j]

# tmp = dp[n][C]; res= dp[n][C]

# Truy vết 
# sum = C; su = 0 
# for i in range(n, 0, -1):
#     if(res <= 0):
#         break
#     if(res == dp[i-1][sum]):
#         continue
#     else:
#         su += V[i]
#         res -= L[i]
#         sum -= V[i]

# print(tmp * K - su)

# Truy Vết (Traceback)

# với mấy bài ko tính hoán vị và chỉ chọn 1 lần a[i]

# mảng 2 chiều
# for i in range(n):
#     for s in range(1, S+1):
        #   dp[i][j] = max(dp[i-1][j], dp[i-1][j-a[i]] + v[i]) 

# for i in range(n):
#       for s in range(S, 0, -1):
#             dp[s] = max(dp[s], dp[s-a[i]] + v[i])

# với bài không tính hoán vị và dùng a[i] nhiều lần

# mảng 2 chiều 

# for i in range(n):
#     for s in range(0, S+1):
        #   dp[i][s] = max(dp[i-1][s], dp[i][s-a[i]] + v[i])

# for i in range(n):
#     for s in range(1, S+1):
        #     if(s >= a[i]):
        #         dp[s] = dp[s-a[i]] + v[i]

 




# với bài tính hoán vị dùng a[i] nhiều lần

# mảng 2 chiều
# for s in range(1, s+1):
#     for i in range(n):










            







            
    

        

            






