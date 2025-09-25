'''
# include <bits/stdc++.h>
using namespace std;


int n;
int a[1000001];
int f[1000001];
void hehe(){
	
	int ma= -1e8;
	int mi= 1e8;
	
	for ( int i=0; i<= n; i++){
		ma= max( { ma, f[i]- mi  , a[i]  } );
		
		
		mi = min( f[i], mi );
	}
	 
	
	cout<< ma<<endl;
}


int main(){
	
	cin>> n;
	for ( int i=1 ; i<= n; i++){
		cin>> a[i];
		f[i]=f[i-1]+ a[i];
	}
	hehe();
}
'''