# bài 1
'''
# include <bits/stdc++.h>
using namespace std;


int n;
int a,b, c,d;

int prime[1000001];

void bns() {
    fill(prime, prime + 1000001, 1);  
    prime[1] = 0;  
    for (int j = 2; j * j <= 1000001; j++) {
        if (prime[j] == 1) {
            for (int i = j * j; i <= 1000001; i += j) {
                prime[i] = 0;  
            }
        }
    }
}
int main(){
	
	
	cin>> n;
	cin>> a >> b >>c >>d;
	
	bns();
	
	for ( int i=a; i<= b; i++){
		bool ok=true;
		for ( int j= c; j<= d; j++){
			if ( prime[i+j]==1){
				ok = false;
				break;
			
			}
			
		}
		if ( ok){
			cout<< "Tam"<<endl;
			return 0;
		}
		
	}
	cout<< "Cam"<<endl;
	return 0;
	
	
	
	
	
}'''


# bài 2:

# bài 2 đề 20

'''
# include <bits/stdc++.h>
using namespace std;

string s;
string X[]={"RWY","RYW","WYR","WRY", "YWR", "YRW"};

int main(){	
	
	cin>> s;
	int res=-1000;
	for ( int i=0; i< 6; i++){
		string x= X[i];
		int d=0;
		for ( int j=0; j< s.size(); j++){
			if ( s[j]== x[ d%3]){
				d+=1;
			}
		}
		res= max( res, d);
	}
	cout<<res<<endl;
	
	
}
'''