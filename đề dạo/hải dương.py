# baif 1:


'''# include <bits/stdc++.h>
using namespace std;


int n;

int main(){
	
	cin>> n;
	
	
	int tong=0;
	if ( n/5>= 3){
		tong+= 160;
		tong+= ( n- (5*3))   *30;
		
	}else{
		for ( int i=1; i<= n; i++){
			if (i>0 && i<= 5){
				tong+= 8;
			}else if ( i> 5 && i<=10 ){
				tong+= 10;
			}else if ( i> 10 && i<= 15){
				tong+= 14;
			}
		}
	}
	
	cout<< tong<<"000"<<endl;
}'''

# baif 2:

'''#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    getline(cin, s);  
    vector< char> res;
    
    res.push_back(s[  s.size()-1   ]);
    for (int i = s.size() - 2; i >= 0; i--) {  
        if (s[i] != ' ') {  
            res.push_back( s[i]);
        } else {
            i=-1;
        }
    }

    
    reverse( res.begin(), res.end());
    for ( char x: res){
    	cout<<x;
	}
}
'''

# bài 3:

'''# include <bits/stdc++.h>
using namespace std;


int main(){
	
	
	int n;
	map< int, int> m;
	while ( cin>> n){
		if ( n==0){
			break;
		}
		m[ n]+=1;
		
	}
	int kaka=0;
	int res=-1e8;
	for( const auto& x: m){
		if ( x.second> res ){
			res= x.second;
			kaka= x.first;
			
		}
	}
	
	cout<< kaka<<" "<<res<<endl;
}'''


# baif 4:

'''# include <bits/stdc++.h>
using namespace std;

int n;

string s;

int main(){
	
	cin>> n;
	
	vector<int> a(n+1, 0);
	cin>> s;
	
	
	for (int i=0; i< s.size(); i++){
		if ( s[i]   =='L'){
			a[i-1]=1;
			a[i]=1;
		}else if ( s[i]=='R'){
			a[i+1]=1;
			a[i]=1;
		}
	}
	int dem=0;
	for ( int i=0; i< n; i++){
		
		if ( a[i]==0){
			dem+=1;
		}
	}
	cout<< dem<<endl;
}'''

# baif 5:








