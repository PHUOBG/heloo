# bài 1: 
'''    
# include <bits/stdc++.h>
using namespace std;


int n,q;

int main(){
	cin>> n>>q;
	
	int res=1;
	
	int hehe=1;
	for (int i=1; i< n; i++){
		hehe= hehe*q;
		res= ( res+ hehe) % 2023;
	}
	cout<< res%2023<<endl;
}

'''

# bài 2:

'''# include <bits/stdc++.h>
using namespace std;


int n,k;

int main(){
	
	cin>> n>> k;
	
	vector< int> prime ( 1000001, 1);
	
	prime[1]= 0;
	for ( int i=2; i*i<= 1000001; i++){
		if ( prime [i]== 1){
			for ( int j= i*i; j<= 1000001; j+=i){
				prime[j]=0;
			}
		}
	}
	
	int dem=0;
	for ( int i=1; i< n; i++){
		if ( prime[i+k]==1  && (i+k < n) && prime[i]==1 ){
			dem+=1;
		}	
	}
	
	cout<< dem<<endl;
}
'''
# bài 3:


'''# include <bits/stdc++.h>
using namespace std;


int n,k;
int a[100001];

map<int,int> m;

int main(){
	
	cin>> n>> k;
	
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		
		m[a[i]]+=1;
		
	}
	int res=0;
	for ( int i=1; i<= n; i++){
		res+= m[a[i]+ k];
	}
	cout<< res<<endl;
	
	
}
'''
# bài 4:

'''# include <bits/stdc++.h>
using namespace std;

int n;
int dp[1001][1001];
int a[1001], b[1001];


int main(){
	
	cin>> n;
	
	
	
	for (int i=1 ; i<=  n; i++   ){
		cin>>a[i]>> b[i];
	}
	
	
	for ( int i=1; i<= n; i++){
		
		for ( int j=1; j<= n; j++){
			
			if ( a[i]==-1 && b[j] == -1  ){
				
				dp[i][j]= max( dp[i-1][j], dp[i][j-1] );
			}else{
				dp[i][j]= dp[i-1][j-1]+1;
			}
		}
	}
	
	cout<< dp[n][n];
}



'''


