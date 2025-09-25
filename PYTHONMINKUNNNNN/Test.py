# def Check(a):
#     n = 0
#     for x in a:
#         if(x % 2 == 0):
#             n+=1
#     return n
              

# with open('filename.inp', 'r') as file:
#     lines = file.readlines()

# data = open('filename.out', 'w')


# for line in lines[1:]:
#     a = list(map(int, line.split()))
#     data.writelines(str(Check(a)) + "\n")
# data.close()


# độ phức tạp
# /số lượng phép toán/
# n càng lớn thì chạy càng chập ( độ dốc càng tăng )
# Câu trả lời phụ thuộc vào các yếu tố như input, 
# ngôn ngữ lập trình và thời gian chạy, kỹ năng code, trình biên dịch, hệ điều hành và phần cứng.

# Chúng ta thường muốn lý giải về thời gian thực hiện theo cách chỉ phụ thuộc vào thuật toán và input của nó.
#  Điều này có thể thực hiện được bằng cách chọn một phép toán cơ bản mà thuật toán thực hiện lặp đi lặp lại 
#  và ta sẽ có độ phức tạp thời gian T (n) là số lượng các phép toán như vậy mà thuật toán thực hiện với một mảng có độ dài n.



def bns(n, k, a):
    left, right = 0, n - 1

    while left <= right:
        mid = (left + right) // 2

        if a[mid] == k:
            return mid + 1  
        elif a[mid] < k:
            left = mid + 1
        else:
            right = mid - 1
    return -1

n,k=map(int,input().split())
a=[ int(i) for i in input().split()]
print(bns(n,k,a))







    