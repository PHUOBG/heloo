# baif 1:

'''# include <bits/stdc++.h>
using namespace std;


int n;
int a[1000001];

int main(){
	cin>> n;
	
	vector< int> C(1000001,1);
	for ( int i=2; i<= sqrt(1000001); i++){
		for ( int j=i*i; j<= 1000001; j+=i){
			C[j]+= i;
			if ( i*i!= j){
				C[j]+= j/i;
			}
		}
	}
	
	
	int dem=0;
	vector< int> temp;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		if ( C[a[i]]   ==a[i]  )  {
			dem+=1;
			temp.push_back( a[i]);
		}
	}
	
	cout<< dem<<endl;
	
	for ( int x: temp){
		cout<< x<<" ";
	}
	
	
	
	
	
	
}




'''
# baif 2;


'''# include <bits/stdc++.h>
using namespace std;


int n;
int a[1000001];
map<int, int> m;

int main(){
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		m[   a[i]   ]+=1;
	}
	
	int dem=0;
	
	for ( int i=1; i<= n; i++){
		if ( m[    a[i] ] != a[i]){	
			dem+= 1;
			
		}
	}
	
	cout<< dem<<endl;
	
	
}'''

# bair4;:
