##################################################### BÀI TẬP CHUYÊN ĐỀ SỐ HỌC #####################################################################################################
# BÀI 1: TÌM K
# Cho hai số n và m, tìm số k sao cho n! chia hết cho m^k nhưng không chia hết cho m^k+1 
# input: 231 125
# output: 18
# HƯỚNG GIẢI: 
# n!/ m^k=  (p1^y1. p2^y2....pn^yn....) / (p1^x1. p2^x2......pn^xn....)^k
#        = p1^(y1-kx1) . p2^(y2-kx2)..... pn^(yn^kxn)
# để n! chia hết cho m^k thì (yi-kxi) >=0 => yi>=kxi => k<=yi/xi 
#  yi>=kxi  thì trong trường hợp này ta phải tìm k nhỏ nhất thì mới  thỏa mãn tất cả các trường hợp của i
# ví dụ y1 = 6, i1 = 2
#       y2 = 4, i2 = 4-> đấy phải tìm k =1 nhỏ nhất thì mới thỏa mãn cả 2 trường hợp của i
# và đối với yêu cầu đề bài rằng "n! chia hết cho m^k nhưng không chia hết cho m^k+1"  thì ví dụ yi=5, xi=3 trong trường 
# yi/xi = 1,66666666 =k nhỏ nhất thì k+1= 2,66666666 nó không thể thỏa mãn 5>= 3. k+1=> PHẢI LẤY K BÉ NHẤT

'''#include <bits/stdc++.h>
using namespace std;

int main() {
   int N,M;
   cin>>N>>M;
   int res=100000;
   for ( int i =2 ;i*i<=M; i++){
   	if (M%i==0){
   		int x=0;
   		while (M%i==0){
   			M/=i; 
   			x+=1;
		   }
		int y=0;
		for (int p=i; p<= N; p*=i){
			y+= (N/p);
		}
		res=min(res,y/x);
	   }
   }
   if (M>1){
   	int dem=0;
   	for (int p=M; p<=N; p*=M){
   		dem+=N/p;
	   }
	   res= min(res, dem);
   }
   cout<<res;
   
   
}
'''

# Bài 2: Số gần hoàn hảo ( 18- Sách)
# số 12 là số gần hoàn hảo vì điều kiện 2* 12 <= 1+2+3+4+6+12 đúng, nhập mảng a kiểm tra cách phần tử có phải số gần hoàn hảo ko
#include <bits/stdc++.h>
# Cách 1: Dùng công thức tính tổng ước
# 12 = 2^2. 3
#->  ((2^3-1)/ 2-1) *  ( (3^2-1/ (3-1))) =28
'''
using namespace std;

int tinh(int n){
	int res=1;
	for (int i =2; i<= sqrt(n); i++){
		int dem=0;
		while (n%i==0){
			dem+=1;
			n/=i;
		}
		if (dem!=0){
			res*=(pow(i,dem+1)-1)/(i-1);
		}
	}
	if (n>1){
		res*=(pow(n,1+1)-1)/(n-1);
	}
	return res;
}

int main(){
	int N;
	int a[N];
	cin>>N;
	for (int i=1; i<=N; i++){
		cin>>a[i];
		if  ( (2*a[i] ) <= tinh(a[i]) ){
			cout<<"1"<<endl;
		}else{
			cout<<"0"<<endl;
		}
	}
	
}
'''
# Cách 2: dùng C[x]: tổng số ước của x (19- Sách)
'''# include <bits/stdc++.h>
using namespace std;

int C[1000003];
//không lây sô do: C[12]= 16
void ham_C(){
	fill( C,C+ 1000000, 1);  // dien 1 tu dau den cuoi
	
	for ( int i=2; i*i<= sqrt(1000000); i++)
		for ( int j= i*i ; j<= 1000000; j+=i){
			C[j]+=i;
			if (i*i!= j) C[j]+=j/i;
		}
}


int main(){
	int n;
	ham_C();
	cin>>n;
	for ( int i=1; i<=n;i++){
		int x;
		cin>>x;
		if (C[x]>=x) cout<<1<<endl;
		else cout<<0<<endl;
	}
}
'''
# code py
'''
N= 1000001
C= [1]* (N+3)
for i in range(2, int(N**0.5)+1):
    for j in range(i*i, N+1,i):
        C[j]+=i
        if (i*i!=j):
            C[j]+=j/i
n = int(input())
a=[ int (i) for i in input().split()]
for i in a:
    if C[i]>= i:
        print("1")
    else:
        print("0")
'''

# Bài 2: Độ cao
# code py
'''
prime = [True] * (1000001)
prime[1]= False
p=2
while (p*p<=1000001):
    if (prime[p]==True):
        for i in range( p*p,1000001,p):
            prime[i]= False
    p+=1

def tinh_tong(n):
    s=0
    while (n>0):
        s+=n%10
        n//=10
    return s

n= int(input())
h= int(input())
dem=0
for i in range(2, n+1):
    if (prime[i]==True and tinh_tong(i)==h):
        print(i)
        dem+=1
print(dem)
'''
# code c++
'''
#include <bits/stdc++.h>
using namespace std;

int prime[1000001];

void bns() {
    fill(prime, prime + 1000001, 1);  
    prime[1] = 0;  
    for (int j = 2; j * j <= 1000001; j++) {
        if (prime[j] == 1) {
            for (int i = j * j; i <= 1000001; i += j) {
                prime[i] = 0;  
            }
        }
    }
}

int tinh_tong(int n){
	int s=0;
	while(n>0){
		s+= n%10;
		n/=10;
	}
	return s;
}
int main(){
	bns();
	int n, h;
	cin>>n>>h;
	int dem=0;
	for ( int i=1; i<=n; i++){
		if (prime[i]==1 && tinh_tong(i)==h){
			cout<<i<<endl;
			dem++;
		}
	}
	cout<<dem;
}
'''
# bài 3: Tìm ước số chung lớn nhất (31- Sách)
# code py
'''
import math
n,m= map(int, input().split())
print(math.gcd(n,m))
'''
# code c++
'''# include <bits/stdc++.h>
using namespace std;

int main(){
	int n,m;
	cin>>n>>m;
	cout<<__gcd(n,m);
}
'''
#bài 4: Tìm số nguyên tố lớn nhất
'''
prime= [ True for i in range(1000001)]
prime[1]= False
p=2
while (p*p<=1000001):
    if (prime[p]==True):
        for i in range(p*p,1000001,p):
            prime[i]=False
    p+=1
s='hhh230hhh17hh' +' ' 
dem=0
p=0
res=0
for i in s:
    if ('0'<=i and i<='9'):
        dem+=1
        p=p*10 + ord(i)-48
    else:
        if prime[p]:
            res=max(res,p)
        p=0
print(dem)
print(res)  
'''

# Bài 5: Cấp số nhân
'''# include <bits/stdc++.h>
using namespace std;

int main(){
	int n,q;
	cin>>n>>q;
	cout<<(pow(q,n)-1)/(q-1) ;
}'''
# Bài 6: Cặp số anh em
'''
n,k=map(int,input().split())

prime= [ True for i in range(1000001)]
prime[1]=False
p=2
while (p*p<=1000001):
    if (prime[p]):
        for i in range(p*p,1000001,p):
            prime[i]=False
    p+=1
dem=0
for i in range(2,n-k+1):
    if prime[i]==True and prime[i+k]==True:
        dem+=1
print(dem)
'''
#code c++
'''# include <bits/stdc++.h>
using namespace std;

int prime[1000001];

void bns() {
    fill(prime, prime + 1000001, 1);
    prime[0] = prime[1] = 0;
    for (int j = 2; j * j <= 1000000; j++) {
        if (prime[j] == 1) {
            for (int i = j * j; i <= 1000000; i += j) {
                prime[i] = 0;
            }
        }
    }
}

int main(){
	bns();
	int dem=0;
	int n,k;
	cin>>n>>k;
	for (int i =1;i<=(n-k);i++){
		if (prime[i]==1 && prime[i+k]==1 ){
			dem++;
		}
	}
	cout<<dem;
}
'''
# Bài 7: Khu vui chơi
'''# include <bits/stdc++.h>
using namespace std;

int main(){
	int n,m;
	cin>>n>>m;
	if (  (6<=n && n<=12) && ((6<=m && m<=12) ) ){
		if (  (m-n)>4  ) {
			cout<< 4*6+ (m-n-4)*3;
		}else{
			cout<<(m-n)*6;
		}
	}
	if (  (12<=n && n<=22) && ((12<=m && m<=22) ) ){
		if (  (m-n)>4  ) {
			cout<< 4*10+ (m-n-4)*5;
		}else{
			cout<<(m-n)*10;
		}
	}
}
'''
# Bài 8: Đếm số
'''# include <bits/stdc++.h>
using namespace std;

int main(){
	long long a,b,c,x;
	cin>>a>>b>>c;
	x= (b/c)- ((a-1)/c);  // a>=1-> bỏ số 1
	cout<< (b-a+1)-x;
}
'''
# Bài 9: Số đặc biệt
'''
# include <bits/stdc++.h>
using namespace std;

int check(int n){
	int res=1;
	for (int i=2; i<= sqrt(n); i++){
		int dem=0;
		while (n%i==0){
			n/=i;
			dem++;
		}
		if (dem!=0){
			res*= (pow(i,dem+1)-1)/ (i-1);
		}
	}
	if (n>1){
		res*=(pow(n,2)-1)/ (n-1);
	}
	return res;
}
int main(){
	int a,b;
	cin>>a>>b;
	int dem=0;
	for (int i=a; i<= (b-a+1);i++){
		if ((check(i)-i)>i){
			dem++;
		}
	}
	cout<<dem;
}
'''
# Cách c[x]
'''# include <bits/stdc++.h>
using namespace std;

int C[1000003];
//không lây sô do: C[12]= 16
void ham_C(){
	fill( C,C+ 1000000, 1);  // dien 1 tu dau den cuoi
	
	for ( int i=2; i*i<= sqrt(1000000); i++)
		for ( int j= i*i ; j<= 1000000; j+=i){
			C[j]+=i;
			if (i*i!= j) C[j]+=j/i;
		}
}


int main(){
	ham_C();
	int a,b;
	cin>>a>>b;
	int dem=0;
	for (int i=a; i<= (b-a+1);i++){
		if (C[i]>i){
			dem++;
		}
	}
	cout<<dem;
}'''
# Bài 10: Phát quà tết
# n là số học sinh nhận quà sao cho số lượng áo và quà của mỗi học sinh bằng nhau, ví dụ 8-12=> có 3 phương án: 1,2,4
# ví dụ 6,30=> có 4 phương án: 1,2,3,6 ----------> tìm số ước của ước chung lớn nhất giữa hai số

'''# include <bits/stdc++.h>
using namespace std;

int main(){
	int a,b,x;
	cin>>a>>b;
	int res=1;
	x= __gcd(a,b);
	for ( int i=2; i<= sqrt(x); i++){
		int dem=0;
		while (x%i==0){
			x/=i;
			dem++;
		}
		if (dem !=0){
			res*=(dem+1);
		}
	}
	if (x>1){
		res*=(1+1);
	}
	cout<<res;
}
'''

# Bài 11: Số gần nguyên tố

'''
#include <bits/stdc++.h>
using namespace std;

int main(){
    bool prime[1000001];
    fill(prime, prime+1000000,true);
    prime[0] = prime[1] = false; 
    for (int p = 2; p * p <=1000000; ++p) {
        if (prime[p]) {
            for (int i = p * p; i <= 1000000; i += p) {
                prime[i] = false;
            }
        }
    }
	int n;
	cin>>n;
	int k= sqrt(n);
	while (true){
		if (prime[k]){
			cout<<k*k;
			break;
		}else{
			k++;
		}
	}

}
'''
# Bài 12: Tìm tích lớn nhất
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
    long long a[3];
    cin>>a[0]>>a[1]>>a[2];
    sort(a,a+3);
    cout<<a[1]*a[2];


}
'''
# Bài 13: Ước chung lớn nhất
'''#include <bits/stdc++.h>
using namespace std;

int main(){
    int n;
    cin >> n;
    int a[n];
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    
    int res = 0; 
    for (int i = 0; i < n-1; ++i) { 
        res =max(res, __gcd(a[i], a[i+1])  );
    }

    cout << res << endl;
}
'''
# Bài 14: Phương trình bậc hai 
'''
# include <bits/stdc++.h>
using namespace std;

int a[100001+3];
int n;
long long ans;
void sub12(){
	for (int i =1; i<= n-2; i++){
		for( int j=i+1; j<= n-1; j++){
			int x= a[i]+a[j];
			int k= lower_bound(a+j+1, a+n+1,x)-a;
			if ( k<= n && a[k]== a[i]+a[j]){
				ans+=2;
			}
		}
	cout<<ans;
	}
}
void sub3(){
	for (long long i=3; i<=n; i++){
		ans+= 2*(i-1)/2;
	}
	cout<<ans;
}
int main(){
	cin>>n;
	for (int i=1; i<=n; i++){
		cin>> a[i];
	}
	sort(a+1, a+n+1);
	if ( n<=3000){
		sub12();
	}else{
		sub3();
	}
}
'''
                                                                                                                    
# bài 15: đếm ước
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int x;
	cin>>x;
	int a[x];
	int n=1;
	for (int i =1; i<= x; i++){
		cin>> a[i];
		n*= a[i];
	}
	int res=1;
	for (int i =2; i<= sqrt(n); i++){
		int dem =0;
		while (n%i==0){
			n/=i;
			dem++;
		}
		if (dem!=0){
			res*= dem+1;
		}
	}
	if (n>1){
		res*= 2;
	}
	cout<<res;
}
'''

# bài 16:tính tổng các ước

'''#include <bits/stdc++.h>
using namespace std;

int main(){
	int a,b;
	cin>> a>>b;
	int dem=0;
	for (int i =1; i<= sqrt(a); i++){
		if ( a%i==0){
			int y= a/i;
			if (b% i==0){
				dem+=i;
			}
			if (b%y==0 && y!=i){
				dem+=y;
			}
		}
	}
	cout<<dem;
}
'''







# bài 17: số hong hoàn hảo
'''#include <bits/stdc++.h>
using namespace std;

int dem(int x){
	int res=1;
	for (int i=2; i<= sqrt(x); i++){
		int dem=0;
		while (x%i==0){
			dem+=1;
			x/=i;
		}
		if (dem!=0){
			res*=( pow(i, dem+1)-1)/(i-1);
		}
	}
	if (x>1){
		res*=( pow(x, 1+1)-1)/(x-1);
	}
	return res;
}


int main(){
	int a,b;
	cin>>a>>b;
	int de=0;
	for ( int i=a; i<=b; i++){
		if (dem(i)-i>i){
			de++;
		}
	}
	cout<<de;
}'''


