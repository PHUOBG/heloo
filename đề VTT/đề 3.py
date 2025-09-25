# bài 1:
'''     
# include<bits/stdc++.h>
using namespace std;

int a,b;

int main(){
	cin>> a>>b;
	
	while ( b!=0){
		int temp=b;
		b= a%b;
		a= temp;
	}
	
	cout<< a;
	
}
'''

# bài 2:

'''     
# include<bits/stdc++.h>
using namespace std;


string s;

int main(){
	
	vector< int> prime (1000001, 1);
	prime[1]= 0;
	for ( int i=2; i*i<= 1000001; i++){
		if ( prime[i]==1){
			for ( int j= i*i; j<= 1000001; j+=i ){
				prime[j]= 0;
			}
		}
	}
	
	
	cin>> s;
	
	
	int demso=0;
	string hehe="";

	int res=-1e8;
	
	
	for ( auto x: s){
		if ( isdigit(x) ){
			demso+=1;
			hehe+=x;
		}else{
			if ( hehe!=""){
				if (prime[stoi(hehe)]==1)  {
					res=max( res,   stoi(hehe)  );
				}
				hehe="";
			}
			
		}
	}
	
	if ( !hehe.empty()){
		if (prime[stoi(hehe)]==1)  {
			res=max( res,   stoi(hehe)  );
		}
	}
	
	cout<< demso<<endl;
	cout<< res<<endl;
}

'''

# string sang số:  stoi(hehe) -> hehe là string



# bài 3:
'''
n, k = map(int, input().split())

a = [0] + list(map(int, input().split()))  

for i in range(1, n+1):
    a[i] = (a[i-1] + a[i]) % k  

dic = {0: 1}  
res = 0

for i in range(1, n+1):
    if a[i] in dic:
        res += dic[a[i]] 
        dic[a[i]] += 1   
    else:
        dic[a[i]] = 1     
print(res)


'''

# bài 4:


'''# include <bits/stdc++.h>
using namespace std;


int a[500001];

int n;
int w[1000001], v[1000001];
int dp[1000001];

int main(){
	
	
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> v[i]>> w[i];
	}
	
	int res=-1e8;
	for ( int i=1; i<= n; i++){
		dp[i]= w[i];
		for ( int j=1; j<i; j++){
			if ( v[i]> v[j]){
				dp[i]= max( dp[i], dp[j]+ w[i]);
			}
			
		}
		res= max( res, dp[i]);
	}
	
	cout<< res<<endl;
}
'''


 
