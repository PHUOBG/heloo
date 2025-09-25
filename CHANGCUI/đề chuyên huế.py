'''# include <bits/stdc++.h>

using namespace std;


int n;
int a[1000001];
int dp[1001][10001];


int main(){
	
	
	cin>> n;
	
	int tong=0;
	for ( int i=1; i<= n; i ++){
		cin>> a[i];
		
		tong += a[i];
		
	}
	
	int s= tong/2;
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= s; j++){
			
			if ( j>= a[i]  ){
				dp[i][j]= max ( dp[i-1][j],   dp[i-1][ j- a[i]]  + a[i]  );
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	vector< int> temp;
	vector< int> temp2;
	int i= n;
	int j=s;
	while ( i>0  && j>0  ){
		
		if ( dp[i][j]!= dp[i-1][j]    ){
			
			temp.push_back( a[i]  );
			j-= a[i];
		}else{
			temp2.push_back( a[i]);
		}
		i-=1;
		
	}
	
	
	
	for ( auto x: temp){
		cout<< x<<" ";
	}
	cout<< endl;
	for ( auto k: temp2){
		cout<< k<<" ";
	}
	cout<< endl;
	cout<<tong - dp[n][s]<<" "<< dp[n][s]  <<endl;

	
}'''

