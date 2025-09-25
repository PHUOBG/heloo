# bài 1:

'''


# include <bits/stdc++.h>
using namespace std;

int a,b;


int main(){
	
	cin>> a>>b;
	
	int dem=0;
	
	for ( int i=1; i*i<= a; i++){
		if ( a% i==0){
			
			int haha= a/i;
			if ( b% (3*i) ==0){
				dem+=i;
			}
			
			if ( b% (3*haha)==0  && haha!=i ){
				dem+= haha;
			}
		}
	}
	
	cout<< dem<<endl;
	
	
}
'''


# bài 2:

'''# include <bits/stdc++.h>
using namespace std;

int n;

int dp[10001];

int main(){
	
	
	cin>> n;
	
	
	
	int ma=-1e8;
	for ( int i=1; i<= n; i++){
		
		string s;
		cin>> s;
		s=" "+s;
		
		
		for ( int j=1; j<= s.size(); j++){
			if ( s[j]== s[i-1]){
				dp[j]= dp[j-1]+1;
			}else{
				dp[j]=1;
			}
			ma= max( ma, dp[j]  );
		}
		
		
	}
	
	cout<< ma<<endl;
}
'''

