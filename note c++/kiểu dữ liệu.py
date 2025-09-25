# priority_queue <{kiểu dữ liệu}, {class container}, {class compare}> {tên priority_queue};
'''
Ta có thể khai báo như sau:

priority_queue<int> pq;
Khi này, phần tử lấy ra ở đầu priority_queue sẽ là số nguyên lớn nhất.  -> ưa tiên lớn

Hoặc ta có thể khai báo:

priority_queue<int, vector<int>, greater<int>> pq;  -> ưa tiên bé
Khi này, phép toán so sánh là greater nên phần tử lấy ra ở đầu priority_queue là số nguyên nhỏ nhất
'''


# sắp xếp giảm dần
'''
Dòng mã sort(t + 1, t + n + 1, greater<int>())
greater<int>()
'''

# Tìm kiếm nhị phân


# BNS
'''
//Cú pháp áp dụng với mảng a[] 
binary_search(a + L, a + R + 1, x)

//Cú pháp áp dụng với vector
binary_search(v.begin() + L, v.begin() + R + 1, x)
'''
### -> trả về true, false

# lower_bound

'''      
//Cú pháp áp dụng trên mảng a[] gồm n phần tử và giá trị tìm kiếm X
lower_bound(a, a + n, X)

//Cú pháp áp dụng trên vector và giá trị tìm kiếm X
lower_bound(v.begin(), v.end(), X)
'''   


'''    

trả về vị trí= k-a   , nếu ko trả về a+n với mảng
còn với vector trả về vị trí đầu tiên >= giá trị cần tìm, nếu không tìm thấy, trả về x.end()
''' 




# upper_bound: khác lower_ bound là tìm giá trị nhỏ nhất > giá trị cần tìm




# sort vector< pair<int,int>> 
'''
	sort(adj.begin(), adj.end(), [](pair<int, int> &a, pair<int, int> &b) {
        return a.second < b.second;
    });
'''



# sort pair
'''  sort( a+1,a+n+1, greater<pair< int, int,>  > ()  ); 
'''




# chuyển xâu thành số lấy xâu đó  - '0'
# '5'- '0'= int 5;




#memset( f, false, sizeof(f));ư






# n!/((n-k)!*k!) : tổ hợp chập

# chỉnh hợp là n!/(n - k)!




# Hàm	Chức năng
# stoi()	Chuyển string thành số int
# stol()	Chuyển string thành số long (tương tự int)