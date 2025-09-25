# bài 1:
'''# include <bits/stdc++.h>
using namespace std;

int a[3];

int main(){
	for ( int i=1; i<= 3; i++){
		cin>> a[i];
	}
	sort( a, a+3);
	cout<< a[3]*a[2];
}
'''

# bài 2:

# bài 5:

'''# include <bits/stdc++.h>
using namespace std;

int n;

int a[100001];
int dp[100001];


int main(){
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	int ma=-1e8;
	dp[1]=1;
	for ( int i=2; i<= n; i++){
		dp[i]=0;
		
		for ( int j=1; j<= i; j++){
			if ( a[i]>  a[j]){
				dp[i]=max( dp[i], dp[j]  +1 );
			}
		}
		ma= max(ma, dp[i]);
	}
	
	cout<< n- ma;
}
'''


