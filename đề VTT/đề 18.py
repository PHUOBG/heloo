# bài 2:
'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[100001];



int main(){
	cin>>n;
	
	int res=0;
	int tong=0;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		if ( a[i] != 0 && a[i]%3==0){
			res+=1;
			tong+= (a[i]);
		}
	}
	
	cout<< res<<endl;
	cout<< ( tong - res* res)/3<<endl;
	
	
	
}
'''


# bài 3:

'''# include <bits/stdc++.h>
using namespace std;

int n;


int main(){
	
	cin >>n;
	for ( int i=1; i<= n; i++){
		int b,k;
		int a[100001];
		cin>> b>>k;
		int tong=0;
		int ma=-10000;
		for ( int i= 1; i<= b; i++){
			cin>> a[i];
			tong+= a[i];
			ma= max( ma, a[i]);
		}
		
		
		if ( tong %k!=0){
			cout<< "NO"<<endl;
		}else{
			if ( ma > ( tong /k)){
				cout<< " NO"<<endl;
			}else{
				cout<< "YES"<<endl;
			}
		}
		
		
	}
}
'''