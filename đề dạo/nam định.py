# bài 1:
'''# include <bits/stdc++.h>
using namespace std;


int n;

int main(){
	cin>> n;
	
	int tong=0;
	while ( n!=0){
		tong+= n%10;
		n/=10;
	}
	
	if ( tong%10 ==9){
		cout<< 1<<endl;
	}else{
		cout<< 0<<endl;
	}
}
'''

# bài 2:


'''

# include <bits/stdc++.h>
using namespace std;


string s;


int main(){
	cin>> s;
	s=" "+s;
	

	
	for (  int i=1;  i<= s.size() ; i++ ){
		
		int dem=1;
		
		while ( i+1<=s.size()  && s[i]== s[i+1]  )  {
			
			dem+=1;
			i+=1;
			
			
		}
		if ( dem>1){
			cout<< dem;
		}
		
		cout<<  s[i];
		
		                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 
		
	}
	
}

'''

# bai 3:
'''# include <bits/stdc++.h>
using namespace std;

int n;


int a[100001];

int main(){
	cin>> n;
	int tong=0;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		tong+=a[i];
	}
	
	cout<< tong/3<<endl;
}'''
# baif 4:
'''# include <bits/stdc++.h>
using namespace std;

int n;


int dem( int x){
	
	
	int temp=1;
		
	for ( int i=2; i<= sqrt( x);  i++){
		int dem=0;
		while ( x%i==0){
			dem+=1;
			x/=i;
		}
		
		temp*= ( dem+1);
	}
	
	if ( x>1){
		temp*= ( x+1);
	}
	
	return temp;
}

int main(){
	
	
	cin>> n;
	
	
	for ( int i=1; i<= n; i++){
		int x;
		cin>> x;
		
		
		while ( dem(x)!=3){
			x+=1;
		}
		cout<< x<<" ";
		
		
		
	}
	
}'''


'''# include <bits/stdc++.h>
using namespace std;

int n;
int f[1000001];


int main(){
	cin>>n;
	
	
	for ( int i=1 ; i*i<= 1000001; i++){

		for ( int j= i; i*j<= 1000001; j++){
			
			if ( i==j){
				f[i*j]+=1;
			}else{
				f[i*j]  +=2;
			}
			
		}
	}
	
	for ( int i=1; i<= n; i++){
		int x;
		cin>>x;
		while ( f[x]!=3){
			x+=1;
		}
		
		cout<< x<<" ";
		
		
	}

}'''

# baif 5:



'''
#include <bits/stdc++.h>
using namespace std;

int n;
int a[10000001];
map<int, int> m;

int main() {
    cin >> n;
    
    set<int> b;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        m[a[i]] += 1;   
        b.insert(a[i]); 
    }
    
    int res = 0;  
    for (auto i = b.begin(); i != b.end(); i++) {
        int x = *i;
        if (m[x] >= 2) {
            res += (m[x] * (m[x] - 1)) / 2;
        }
    }
    
    cout << res << endl;
    
    return 0;
}
'''


