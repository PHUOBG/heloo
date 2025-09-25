# bài 1:
'''
# include <bits/stdc++.h>
using namespace std;

int l,r ;

int res; 



int main(){
	cin>>r>>l;
	
	int N=l+5;
	vector< int> C(N+3, 1);
	
	for ( int i=2; i<= sqrt(N); i++){
		for ( int j= i*i; j<= N; j+=i){
			C[j]+=i;
			if ( i*i!=j){
				C[j]+= j/i;
			}
		}
	}
	
	for ( int i=r; i<=l; i++){
		if ( C[i] >i ){
			res+=1;
		}
	}
	
	cout<<res<<endl;
}
'''

# bài 2:

'''
# include <bits/stdc++.h>
using namespace std;

int n,m;
int a[1000001];
int f[1000002];
int res;

int main(){
	cin>> n>>m;
	
	for (int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+a[i];
	}
	
	for ( int i=1; i<= n; i++){
		int x= lower_bound(f, f+i, f[i]- m ) -f ;  // neu tim thay tra ve i(vi tri con tro)+f, neu ko tim thay tra ve n+ f;
		res+= ( i-x);
	}
	cout<<res<<endl;
}
'''


# bài 3:





# bài 4:
'''
# include <bits/stdc++.h>
using namespace std;

int n,k;
int a[101];

bool check(int mid){
	
	int dem=1;
	int temp=0;
	for ( int i=1 ; i<= n; i++){
		if ( temp+ a[i] > mid ){
			temp= a[i];
			dem+=1;
			if ( dem> k){
				return false;
			}	
		}else{
			temp+=a[i];
		}
	}
	return true;
}


int main(){
	cin>> n>>k;
	
	int tong=0;
	int ma=0;
	for( int i=1; i<= n; i++){
		cin>> a[i];
		ma= max(ma, a[i]);
		tong += a[i];
	}

	
	int res=tong ;
	
	int l=ma; 
	int r= tong;
	while ( l<= r){
		int mid= (l+r)/2;
		if ( check( mid)){
			res=mid;
			r= mid-1;
		}else{
			l= mid+1;
		}
	}
	cout<< res<<endl;
}
'''