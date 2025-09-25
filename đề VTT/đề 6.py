# bài 1:

'''# include <bits/stdc++.h>
using namespace std;


int a,b;


int main(){
	
	cin>> a>>b;
	
	while (b!=0){
		int temp=b;
		b= a%b;
		a= temp;
	}
	
	int res=1;
	for ( int i=2; i<= sqrt(a); i++){
		
		int dem=0;
		while ( a% i==0){
			a/=i;
			dem+=1;
		}
		res*= (dem+1);
		
	}
	if ( a>1){
		res*= ( 1+1);
	}
	
	cout<< res<<endl;
	
	
	
}
'''
# bài 2:

'''  
# include <bits/stdc++.h>
using namespace std;


int n;

int main(){
	cin>> n;
	
	vector< int> prime(10001,1 );
	prime[1]=0;
	
	for ( int i=2; i*i<= 10001; i++){
		if (prime[i]==1){
			for ( int j= i*i; j<= 10001; j+=i){
				prime[j]= 0;
			}
		}
	}
	
	for ( int i=sqrt(n); i<= n; i++){
		if (prime[i]==1){
			cout<< i*i<<endl;
			return 0;
		}
	}
}
'''


# bài 3:


'''    
# include <bits/stdc++.h>
using namespace std;

int n,k;
int a[1000001];
int f[1000001];

int main(){
	cin>>n>>k;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
	}
	
	
	int res=0;
	for ( int i=1; i<= n; i++){
		
		int x= lower_bound(f, f+i, f[i]- k) -f;
		
		res+= i-x;
	}
	
	
	cout<< res<<endl;
	
}

'''


# bài 4:

