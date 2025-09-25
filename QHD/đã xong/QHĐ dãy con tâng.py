# Lý THUYẾT

# Gọi F(i) là dãy con tăng dài nhất kết thúc ở A(i), ta có công thức tính:
#     F(1)=1
#     F(i) = max(i, f(j)+1)
# đK: A(i)> A(j)
# Kết quả bài toán là : Max(F)

# https://thptchuyen.ntucoder.net/Problem/Details/9868
'''
#include <bits/stdc++.h>
using namespace std;

int dp[1001];
int a[1001];

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n;
    cin>> n;
    
    for (int i=0; i<n; i++){
    	cin>>a[i];
	}
	dp[1]=1;
	int res=1;
	for (int i=1; i<n; i++){
		for (int j=0; j<i; j++){
			if ( a[j]<a[i]){
				dp[i]= max(dp[i], dp[j]+1);
			}
		}
		res= max(res, dp[i]);
	}
	cout<< res<<endl;
	
    return 0;
}
'''

# Lý thuyết


# f[i] là dãy con tăng dài nhất tại a[i]
# f[1]=1
'''
int result = 1;
for (int i=1; i<=n; i++) {
    f[i] = 0;
    for (int j=0; j<i; j++) if (a[j] < a[i]) {
        f[i] = max(f[i], f[j] + 1);
    }
    result = max(result, f[i]);
}
'''
# bài tập
'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1000001];
int res;
int f[1000001];

int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	for ( int i=1; i<= n; i++){
		f[i]=0;
		for ( int j=0; j< i; j++){
			if ( a[j]< a[i]){
				f[i]= max( f[i], f[j]+1);
			}
		}
		res= max( res, f[i]);
	}
	cout<<n- f[n];
	
	
}
'''

# tối ưa quy hoạch động dãy con tăng cho những trường hợp lớn hơn 10^3  :vvvvvv

# dùng lowerbound.....
'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1001];
int dp[1001];

int main(){
	cin>> n;
	vector<int> b(n);  // lua các phan tu cua day con tang dan
	int ma=0;
	
	for ( int i=0; i< n; i++){
		cin>> a[i];
		b[i]=1e8;
	}
	
	for ( int i=0; i<n; i++){
		dp[i]= lower_bound( b.begin(), b.end()+ ma+1,a[i] )- b.begin()  ;  // tim trong b gia tri >=a[i]
		ma = max( ma, dp[i]+1);// cap nhat do dai day con tang
		b[dp[i]]= a[i];  // cho a[i] thoai man be hon do vao b[i]	
	}
	
	cout<< ma<<endl;
	// truy vet
	
	vector<int> LIS;
	for ( int i= ma; i>=0; i--){
		if ( ma== dp[i]+1){
			LIS.push_back( a[i]);
			ma-=1;
		}
	}
	
	sort( LIS.begin(), LIS.end());
	for ( auto x: LIS){
		cout<< x<<' ';
	}
	
}
'''




# 