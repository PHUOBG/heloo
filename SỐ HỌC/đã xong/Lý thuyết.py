
###############################################  KĨ THUẬT TỐI ƯA BẰNG MATH  ####################################################################################################################################################################


# 1. Số nguyên tố: Là số nguyên dương lớn hơn 1 và chỉ có 2 ước nguyên dương là 1 và chính nó.

# 2. Phi hàm Euler: Là hàm tính số lượng số nguyên tố cùng nhau của một số.
# + Hai số nguyên tố cùng nhau là hai số có UCLN = 1. vd (2,5) (3,8) (10,13)

# + Bài tập 1: kiểm tra xem hai số a,b có phải là hai số nguyên tố cùng nhau không
# + code 
'''
#include <bits/stdc++.h>
using namespace std;
#define ll long long
ll gcd(ll a,ll b){
	if (b==0){
		return a;
	}
	return gcd(b,a%b);
}
int main(){
	ll a,b;
	cin>> a>>b;
	if (gcd(a,b)==1){
		cout<<"yes";
	}else{
		cout<<"no";
	}
}
'''
# + Bài tập 2: đếm từ 1->n có bao nhiêu cặp số (n,i) là số nguyên tố cùng nhau
# + Sử dụng phi hàm euler: 
#     CÔNG THỨC:  Φ(n)= n *(1-1/p1)*(1- 1/p2)*(1-1/p3)*.....*(1- 1/pr)
#     ->trong đó p1....pr là các thừa số nguyên tố
#     ví dụ:   N = 60 = 2^2 * 3^1 * 5^1 => Φ(60) = 60 * (1 - 1/2) * (1 - 1/3) * (1 - 1/5) = 16
# + code:
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	int res=n;
	for (int i=2; i<= sqrt(n); i++){
		if (n%i==0){
			res= res- res/i ;
			while (n%i==0){
				n/=i;
			}
		}
	}
	if (n>1){
		res=res -res/n;
	}
	cout<<res;
}
'''
#  PHÂN TÍCH THỪA SỐ NGUYÊN TỐ 
# code py
'''
n= 60
a=[]
for i in range(2, int(n**0.5)+1):
        while (n%i==0):
            a.append(i)
            n/=i
if (n>1):
    a.append(n)
print(a) # 2,2,3,5
'''
'''
n= 60
a=[]
for i in range(2, int(n**0.5)+1):
    if (n%i==0):
        a.append(i)
        while (n%i==0):
            n/=i
if (n>1):
    a.append(n)
print(a) # 2,3,5
'''
# code c++ ( này mới chuẩn nè:))))  )
'''
	int kaka= dist[t];
		
		for ( int i=2; i<= sqrt(kaka); i++){
			while ( kaka%i==0){
				kaka/=i;
				cout<< i<<' ';
			}
		}	
		if (kaka>1){
			cout<< kaka<<endl;
		}
  
'''
    
# 3. Số nguyên tố cùng nhau: Là 2 số có ước chung lớn nhất là 1

# 4. Số hoàn hảo (Tuỳ định nghĩa đề bài): Là số có tổng các ước số nguyên dương lớn hơn chính nó.
# TỔNG ƯỚC > N
# 5. Số giả hoàn hảo (Tuỳ định nghĩa đề bài): Là số có tổng các ước số nguyên dương bằng chính nó.
# TỔNG ƯỚC = N
# 6. Số chính phương: Là số có căn bậc 2 là một số nguyên.
# N**0.5 = INT
# 7. Dãy số có quy luật và một số công thức:
# 	1+2+3+…+n = (n(n+1))/2. 
# 	1+3+5+…+n = n^2.
# 	2+4+6+…+n = n(n+1). 
# 	1+4+9+…+n = (n(n+1)(2n+1))/6.

# Tổng của cấp số cộng: n/2 *(2*u1+(n-1)*d) hoặc n/2 *(u1+un)
# Tổng của cấp số nhân: u1*(q^n-1) / q-1
# 8. Định lý đồng dư (Tính chất phép mod):
# -	(a+b)%c = (a%c + b%c)  %c.
# -	(a.b)%c = ((a%c).(b%c))  %c.

# 9. GCD & LCM:
# 	GCD(a, b) = GCD(b, a%b).


'''
long long gcd(long long a, long long b) {
    while (b != 0) {
        long long temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}'''



# 	LCM(a, b) = a/ (GCD(a,b)) .b = (a.b)/(GCD(a,b)).




# 10. Công thức Legendre: (Nội dung bổ sung)
# 	v_p=n!=⌊N/p⌋+⌊N/p^2 ⌋+⌊N/p^3 ⌋+⋯

# 11. Nguyên lý lồng chim bồ câu (Dirichlet): (Nội dung bỏ)
# Nguyên lý lồng chim bồ câu nói về việc nếu số chim nhiều hơn số ngăn thì có ít nhất một ngăn có nhiều hơn một con.
# 	Định lý 1: Nếu có nhiều hơn k đồ vật được đặt vào trong k thùng, thì có ít nhất 1 thùng chứa 2 đồ vật hoặc nhiều hơn 2 đồ vật.
# 	Ví dụ 1: 367 người có ít nhất 2 người trùng ngày sinh vì 1 năm có nhiều nhất 366 ngày.
# 	Ví dụ 2: Thang điểm là các số nguyên từ 0 → 100. Một lớp học cần phải có bao nhiêu sinh viên để đảm bảo trong mọi môn đều có ít nhất 2 sinh viên nhận cùng điểm? Ít nhất 102 sinh viên.
# 	Định lý 2: Nguyên lý Dirichlet tổng quát: Nếu có N đồ vật đặt vào trong k hộp, sẽ tồn tại 1 hộp chứa ít nhất ⌈N/k⌉ vật.
# 	Ví dụ 4: Trong 100 người có ít nhất ⌈100/12⌉ = 9 người cùng tháng sinh.
# 	Ví dụ 5: Cần phải có tối thiểu bao nhiêu sinh viên ghi tên vào lớp toán để chắc chắn rằng sẽ có ít nhất 6 người đạt cùng 1 điểm thi, nếu thang điểm gồm 5 bậc: A, B, C, D, F?
# ⌈N/5⌉ = 6, ta có N/5 + 1 = 6 thì N = 25, vậy để có ít nhất 6 người 6 thì N tối thiểu sẽ là 26.

# 12. Dấu hiệu chia hết: (Nội dung bổ sung):
# 	Dấu hiệu chia hết cho 2: Chữ số tận cùng là các số chẵn: { 0; 2; 4; 6; 8 }.
# 	Dấu hiệu chia hết cho 3: Tổng các chữ số chia hết cho 3.
# 	Dấu hiệu chia hết cho 4: Hai chữ số tận cùng chia hết cho 4.
# 	Dấu hiệu chia hết cho 5: Chữ số tận cùng là 0 hoặc 5.
# 	Dấu hiệu chia hết cho 6:Tổng các chữ số chia hết cho 3 và chữ số tận cùng là một số chẵn.
# 	Dấu hiệu chia hết cho 7: Cộng thêm 3 lần chữ số tận cùng vào 2 lần phần còn lại được một bội của 7.
# 	Dấu hiệu chia hết cho 8: Ba chữ số sau cùng tạo thành số chia hết cho 8.
# 	Dấu hiệu chia hết cho 9: Tính tổng các chữ số, được kết quả chia hết cho 9.


####################################################### SỐ HỌC #####################################################################################################

# 1. CÔNG THỨC LEGENDRE
# + N chia kết cho p^k -> tìm k lớn nhất 
# Ví dụ N = 35 và p = 3 thì bậc của 3 trong 35! = 35 / 3 + 35 / 9 + 35 / 27 = 11 + 3 + 1 = 15
#+ code
# py
'''
n= 35
p=3
i=p
res=0
while (i<=n):
    res+= n//i
    i*=p
print(res)
'''
# c++
''' 
#include <bits/stdc++.h>
using namespace std;

int main(){
	int n,p;
	int res=0;
	cin>>n>>p;
	for (int i=p; i<=n;i*=p){
		res+= n/i;
	}
	cout<<res;
}
'''

# 2. ĐẾM SỐ LƯỢNG ƯỚC CỦA N
# ví dụ 12= 2^2*3
# có số ước là (1,2,3,4,6,12)-> (2+1)*(1+1) = 6
# + code
# py
'''
n=12
res=1
for i in range(2,int(n**0.5)+1):
    dem=0
    while (n%i==0):
        n/=i
        dem+=1
    if dem !=0:
        res*=(dem+1)
if (n>1):
    res*=(1+1)
print(res)
'''
# c++
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	vector<int> a;
	int res=1;
	for (int i=2;i<=sqrt(n); i++){
		int dem=0;
		while (n%i==0){
			dem+=1;
			n/=i;
		}
		if (dem!=0){
			res*=(dem+1);
		}
	}
	if(n>1){
		res*=(1+1);
	}
	cout<<res;
}
'''
# 3. Tính tổng ước
# 12 = 2^2. 3
#->  ((2^3-1)/ 2-1) *  ( (3^2-1/ (3-1))) =28
# py
'''
n=12
res=1
for i in range(2,int(n**0.5)+1):
    dem=0
    while (n%i==0):
        n/=i
        dem+=1
    if dem !=0:
        res*=( i**(dem+1)-1)/ (i-1)
if (n>1):
    res*=(n**2-1)/n-1
print(res)
'''
# c++
'''#include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	vector<int> a;
	int res=1;
	for (int i=2;i<=sqrt(n); i++){
		int dem=0;
		while (n%i==0){
			dem+=1;
			n/=i;
		}
		if (dem!=0){
			res*= (pow(i, dem + 1) - 1) / (i - 1);
		}
	}
	if(n>1){
		res*= (pow(n, 2) - 1) / (n - 1);
	}
	cout<<res;
}


'''
######## Tổng ước theo cách C[x]##############################
'''
N= 1000001
C= [1]* (N+3)
for i in range(2, int(N**0.5)+1):
    for j in range(i*i, N+1,i):
        C[j]+=i
        if (i*i!=j):
            C[j]+=j/i
'''


# 4. Tính số ước của n code f[n]

# code 
# f[n] là số lượng ước của n, ví dụ f[12]=6
# gọi x là ước của n thì x*y cũng là ước của n
# xét tất cả các cặp x<y, x*y sẽ tăng được hai ước 
'''
#include <bits/stdc++.h>
using namespace std;
// với một i từ 1->n, ta xét hai trường hợp
// trường hợp 1: i*i-> thêm 1 ước
// trường hợp 2: i*j-> thêm 2 ước 
int main(){
	int f[12]= {0};
	for (int i=1; i*i<=12; i++){
		f[i*i]=1;
		for (int j= i+1; i*j<=12; j++){
			f[i*j]+=2;
		}
	}
	cout<<f[12];
}
'''
# 5. Tổng các ước f[n]
# gọi f[n] là tổng tất cả các ước của n 
# f[12]= 1+2+3+4+6= 16 
# gọi x là ước của n, tồn tại x*y cũng là ước của n nên tăng f[x*y] lên x+y 
# ** do số 1 là ước của mọi số nên f[n] ban đầu được khởi tạo là 1
#code 
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int f[12]= {0};
	for (int i = 1; i*i<=12; i++ ){
		f[i*i]+=i;
		for (int j=i+1; i*j<=12; j++){
			f[i*j]+=i+j;
		}
	}
	cout<<f[8]; // f[8]=1+2+4+8=15
}
'''
# 6. Tổng các thừa số nguyên tố

# code
'''
# c++
#include <bits/stdc++.h>
using namespace std;

int main(){
	int f[21]= {0};
	for (int i=2; i<=20; i++){
		if (f[i]==0)
			for ( int j=1; i*j<=21; j++){
				int p= i*j;
				while (p%i==0){
					f[i*j]+=i;
					p/=i;
				}
			}
		
	}
	cout<<f[20]; // f[20]= 2+2+5=9
}
'''
# 7. Tổng các thừa số nguyên tố khác nhau

# f[n] là tổng các thừa số khác nhau
# f[20]=2+5=7
# nếu x là số nguyên tố thì ta cộng thêm x vào vị trị x*y ( ví dụ số 3 là số nguyên tố thì cộng thêm 3 vào f[6])
# code
'''#include <bits/stdc++.h>
using namespace std;

int main(){
	int f[21]= {0};
	for (int i=2; i<=20; i++){
		if (f[i]==0)
			for ( int j=1; i*j<=21; j++){
				f[i*j]+=i;
			}
		
	}
	cout<<f[20];
}

'''
# 8. tính số lượng số nguyên tố cùng nhau từ 1-> n 
# gọi f[n] là số lượng số nguyên dương nhỏ hơn n và là số nguyên tố cùng nhau
# ví dụ: f[1]=1; f[3]=2; f[4]= 2
# code
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int f[100]={0};
	for (int i=1; i<=100; i++){
		f[i]=i;
		for (int i=2; i<=100;i++ ){
			if ( f[i]==i){
				for (int j=1; i*j<=100; j++){
					f[i*j]= f[i*j]/i*(i-1);
				}
			}
		}
	}
	cout<<f[3];
}
'''
# 9. Tính tổng tất cả các số là ước hoặc bội của n
# f[n] là tổng tất cả các ước và bội nguyên dương của n
# code
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int f[100001]={0};
	for (int i=1; i<=1e5; i++){
		for (int j=i*2; j<=1e5; j+=i){
			f[i]+=j;
			f[j]+=i;
		}
		f[i]+=i;
	}
	for (int i=1; i<=100001; i++){
		cout<<f[i];
	}
}

'''

# 10. Tính chất của số chính phương
# - là số căn bậc ra là một số tự nhiên, hay là bình phương của một số nguyên
# - khi phân tích một số chính phương ra thừa số nguyên tố ta được các thừa số là lũy thừa của một số nguyên tố ( số mũ chẵn)
# -> ví dụ số 9 là số chính phương, 9=3^2 
# - số ước của số chính phương luôn là số lẻ (vì số mũ chẵn +1 => số ước lẻ:))) đơn giản )

############################################################### BÀI TẬP#########################################################################################################

     
     
     
     
     
     
     
     
#### MOD Số âm cho chuẩn ################### f[i]%k +k ############# CHUẨN 