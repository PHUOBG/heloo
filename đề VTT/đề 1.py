# bài 1:


'''  
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1001];
int f[1001];
int main(){
	cin>> n;
	f[0]=0;
	for ( int i=1 ; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+a[i];
	}
	
	
	for ( int i=1; i<= n; i++){
		if ( f[n]- f[i ]==  f[i]- f[0]  ){
			
			cout<< i<<endl;
			return 0;
		}
	}
	cout<<0<<endl;
	return 0;
	
	
	
}
'''

# bài 2:
'''

 # include <bits/stdc++.h>
using namespace std;

int n,k;
int a[2001];





int main(){
	
	cin>> n>>k;
	for ( int i=1; i<=  n; i++){
		cin>> a[i];
	}
	
	int res=1e8;
	int ahi=0;
	for ( int i=1; i<= n; i++){
		
		int s=0;
		
		for ( int j=i; j<= n; j++){
			s+= a[j];
			if ( s==k && j-i+1<res  ){
				res= j-i+1;
				ahi=i;
			}
		}
	}
	
	cout<<ahi<<" "<< res;	
	
	
	
}
'''

# bài 3: bỏ




