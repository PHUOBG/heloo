# n = int(input())
# a = [int(x) for x in input().split()]
# def Link(l, r, mid):
#     sumL = 0; sumR = 0
#     maxSumL = 0; maxSumR = 0

#     for i in range(mid + 1, r + 1):
#         sumR += a[i]
#         maxSumR = max(maxSumR, sumR)
    
#     for i in range(mid, l - 1, -1):
#         sumL += a[i]
#         maxSumL = max(maxSumL, sumL)
    
#     return maxSumR + maxSumL


# def CDT(l, r):
#     if(l == r): return a[l]

#     mid = (l+r)//2
#     return max(CDT(l, mid), CDT(mid + 1, r), Link(l, r, mid))

# print(CDT(0, n-1))








   
