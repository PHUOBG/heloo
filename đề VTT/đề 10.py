# bài 1:

'''
# include <bits/stdc++.h>
using namespace std;

int n;
int dp[1001];
vector<int> a;

bool check( int x){
	for ( int i=2; i*i<= x; i++){
		if ( x%i==0){
			return false;
		}
	}
	return true;
}

int main(){
	for ( int i=2; i<= 1001;i++){
		if (check(i)){
			a.push_back(i);
		}
	}
	
	
	for ( int i=0; i< a.size(); i++){
		for ( int s=1001; s>= a[i]; s--){
			for ( int k=1; k<= 2; k++){
				if ( s>=k*a[i]){
					dp[s]= max( dp[s], dp[s-k*a[i] ]   +k );
				}
			}
		}
	}
	
	
	while ( cin>> n){
		if ( n==1){
			cout<<1<<endl;
		}else{
			cout<< dp[n]<<endl;
		}
	}
	
}
'''


# bài 2:
'''# include <bits/stdc++.h>
using namespace std;

int n,k,b;
int a[1001];
int sum=0;
int main(){
	cin>> n>>k>>b;
	
	for ( int i=0; i<n; i++){
		cin>> a[i];
	}
	b= ( b-1)%n;  // tìm vị trí
	for ( int i=0; i<k; i++){
		sum+= a[(b+i)%n];
	}
	cout<< sum;
}
'''

