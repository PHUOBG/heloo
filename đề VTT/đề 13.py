# bài 2:
'''
# include <bits/stdc++.h>
using namespace std;

int n,k;

long long a[401];
long long dp[401][401];

int main(){
	
	cin>> n>>k;
	// k: so lan thay doi
	
	for( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	// dp[i][j] la do lang phi nho nhat tai vi tri i thuc hien j lan thay doi
	for ( int i=0; i<= n; i++){
		for( int j=0; j<= k; j++){
			dp[i][j]= 1e18; 
		}
	}
	
	dp[1][0]=0;  // tai vi tri 1, 0 lan thay doi thi R= a[1]-> R- a[1]=0
	
	for ( int i=2; i<= n; i++){
		long long s=0;
		long long ma=0;
		for ( int j=i; j>0; j--){
			s+= a[j]; // tong doan tu 1->
			ma= max( ma, a[j]);   // khi chua thay doi, thi se lay do cao lon nhat
			// tong nguyen doan tu 1->i, 0 thay doi
			
			
		}
		dp[i][0]= ma*i - s;
		
	}

	// da co dp[1][0] ( tai 1 chi duoc thay doi 1 lan)
	for ( int i=2; i<= n; i++){
		for ( int  d=1; d<= k; d++){
			long long s=0; long long ma=0;
			
			for ( int j=i; j>0; j--){
				
				s+= a[j];
				ma= max( ma, a[j]);
				dp[i][d]= min( dp[i][d], dp[ j-1][d-1]+ ma*(i-j+1)- s  );
				
			}
			 
			
		}
		
		
	}
	cout<< dp[n][k];
	
	
}'''