# bài 2 

'''   
# include <bits/stdc++.h>
using namespace std;

int n,s;
int a[100001];
int res;

bool check( int mid){
	
	int tong=0;
	for ( int i=1; i<= n; i++){
		if ( a[i]>=mid){
			tong+= a[i]- mid;

		}
	}
	return tong>= s;
}

int main(){
	
	cin>>n>> s;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	
	int l= 0; int r= *max_element(a+1, a+n+1);
	
	while ( l<= r){
		int mid= ( l+r)/2;
		
		if ( check(mid)){
			res= mid;
			l= mid+1;
		}else{
			r= mid-1;
		}
	}
	cout<< res<<endl;
}
'''


# bài 3:

# ví dụ 12= 2^2*3
# có số ước là (1,2,3,4,6,12)-> (2+1)*(1+1) = 6



'''

# include <bits/stdc++.h>
using namespace std;

int n;


int main(){
	
	cin>> n;
	
	int tich=1;
	for ( int i=1; i<= n; i++){
		int x;
		cin>> x;
		tich*= x;
	}
	
	
	int res=1;
	for ( int i=2; i<=sqrt( tich); i++){
		
		int dem=0;
		while ( tich%i==0){
			tich/=i;
			dem+=1;
		}
		
		res*= ( dem+1);
	}
	
	if ( tich>1){
		
		res*= ( 1+1);
	}
	
	cout<< res<<endl;
	
}
'''


