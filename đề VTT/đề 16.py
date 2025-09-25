# bài 1:

'''# include <bits/stdc++.h>
using namespace std;


int a,b;

int main(){
	cin>> a>>b;
	
	vector<int> C(100001,1);
	
	for ( int i=2; i<= sqrt( 100001); i++){
		for (int j=i*i; j<= 100001; j+=i){
			
			C[j]+=i;
			if ( i*i!=j){
				C[j]+= j/i;
			}
		}
	}
	
	
	int dem=0;
	for ( int i=a; i<= b; i++){
		if ( C[i]>i){
			dem+=1;
		}
	}
	
	cout<< dem<<endl;
}'''


# bài 2:

'''    
# include <bits/stdc++.h>
using namespace std;

int n,m;

int a[1001];

int main(){
	cin>> n>>m;
	
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	sort( a+1, a+n+1, greater<int> ());
	
	int dem=0;
	int i=1;
	while ( m>0 && i<= n){
		
		if ( m- a[i]  >0){
			m-= a[i]-1;
			dem+=1;
		}else{
			m-=a[i];
			dem+=1;
		}
		i+=1;
	}
	
	if ( n==1 && a[i]>= m){
		cout<< 1;
	}else if ( m>0){
		cout<< -1<<endl;
	}else{
		cout<< dem<<endl;
	}
}
'''



