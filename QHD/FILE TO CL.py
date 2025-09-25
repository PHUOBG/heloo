# qhđ đường đi trên lưới
# https://thptchuyen.ntucoder.net/Problem/Details/4668
'''
#include <bits/stdc++.h>
using namespace std;

int dp[501][501];
int a[501][501];

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int m, n;
    cin >> m >> n;
    
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            cin >> a[i][j];
        }
    }
// buoc co so
    dp[1][1] = a[1][1];  
    for (int j = 2; j <= n; j++) {
        dp[1][j] = dp[1][j-1] + a[1][j];
    }
    for (int i = 2; i <= m; i++) {
        dp[i][1] = dp[i-1][1] + a[i][1];
    }

    for (int i = 2; i <= m; i++) {
        for (int j = 2; j <= n; j++) {
            dp[i][j] = max(dp[i-1][j], dp[i][j-1]) + a[i][j];
        }
    }
    
    cout << dp[m][n] << endl;
    return 0;
}
'''


# XÂU CON CHUNG
'''   
# include<bits/stdc++.h>
using namespace std;


int n;
int a[10001];
int b[10001];
int f[10003][10003];

int main(){
	
	cin>>n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	
	}
	
	for ( int i=1; i<= n; i++){
		b[i]= a[n-i+1];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			if ( a[i]== b[i]) {
				f[i][j]= f[i-1][j-1]+1;
			}else{
				f[i][j]= max( f[i-1][j], f[i][j-1]);
			}
		}
	}
	
	cout<< n-f[n][n]<<endl;
}
'''


# DÃY CON TĂNG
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





 