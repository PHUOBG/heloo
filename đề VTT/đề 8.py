# bài 1:


'''   
# include <bits/stdc++.h>
using namespace std;

int n,q;
int a[100001];
int Q[100001];
int dp[100001];

int main(){
	cin>>n>>q;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	for ( int i=1; i<= q; i++){
		cin>> Q[i];
	}
	
	
	for ( int i=1; i<= q; i++){
		int ma=0;
		for ( int j=1; j<= n; j++){
			if (Q[i]  >=  a[j]  ){
				dp[j]= dp[j-1]+ 1;
			}else{
				dp[j]=0;
			}
			ma= max( ma, dp[j]);
		}
		cout<< ma<<endl;

	}
	
}
'''

# bài 2:


# bài 3:


'''  
# include <bits/stdc++.h>
using namespace std;


int n,k;
long long a[401];

long long dp[401][401];

int main(){
	cin>> n>>k;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= k; j++) {
            dp[i][j] = 1e8; 
        }
    }
    
	dp[1][0]=0;
	for ( int i=2; i<= n; i++){
		long long s=0;
		long long ma= 0;
		for ( int j=i; j>0; j--){
			s+= a[j];
			ma= max( ma, a[j]);
		}
		dp[i][0]= ma*i - s;
	}
	
	
	
	for ( int i=2; i<= n; i++){
		for ( int d=1; d<= k; d++){
			long long s=0; long long ma=0;
			for ( int j=i; j>1; j--){
				s+= a[j];
				ma= max( ma, a[j]);
				dp[i][d]= min( dp[i][d], dp[j-1][d-1] + ma*(i-j+1) - s) ;
			}
		}
	}
	cout<<dp[n][k];
}
'''