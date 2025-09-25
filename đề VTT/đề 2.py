# bài 1:


'''# include <bits/stdc++.h>
using namespace std;


int n;



int main(){
	cin>> n;
	int x;
	
	vector<int> C(1000001,1);
	for ( int i=2; i<= sqrt(1000001); i++){
		for ( int j=i*i; j<= 1000001; j+=i){
			C[j]+= i;
			if ( i*i!= j){
				C[j]+= j/i;
			}
			
		}
	}
	
	for ( int i=1; i<= n; i++){
		cin>> x;
		
		if ( 2*x<= C[x]+ x){
			cout<< 1<<endl;
		}else{
			cout<< 0<<endl;
		}
	}
	
 
	
	
	
} '''

# bài 2:
'''

# include <bits/stdc++.h>
using namespace std;


int n,k;

int tong( int n){
	
	int res=0;
	while ( n>0){
		res+= n%10;
		n/=10;
	}
	return res;
}

int main(){
	cin>> n>>k;
	
	vector<int > prime( 1000001, 1);
	
	prime[1]=0;
	
	for ( int i=2; i*i<= 1000001; i++){
		if ( prime[i]== 1){
			for ( int j=i*i; j<= 1000001; j+=i){
				prime[j]= 0;
			}
		}
	}
	
	int dem=0;
	for ( int i=1; i<= n; i++){
		if ( prime[i]  && tong(i)== k ){
			cout<< i<<endl;
			dem+=1;
		}
	}
	
	cout<< dem<<endl;
	
}

'''


# bài 3:
'''
# include <bits/stdc++.h>
using namespace std;


int n;
int a[1000001],b[1000001];

int main(){
	
	
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	for ( int i=1; i<= n; i++){
		cin>> b[i];
	}
	
	sort( a+1, a+n+1);
	sort( b+1, b+n+1);
	
	int i=1; int j=n;
	int res=1e8;
	while ( i<= n   && j>= 1  ){
		res= min ( res, abs( a[i]+ b[j]));
		if ( a[i]+ b[j]  <0  ){
			i+=1;
		}else{
			j-=1;
		}
	}
	cout<<res<<endl;
	
}
'''



# bài 4:




