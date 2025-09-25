# bài 1:

#36/2=18-> 2 là ước của 36 -> 36/18=20> 18 là ước của 36


'''
# include <bits/stdc++.h>
using namespace std;

long long a,b;

long long gcd(long long a, long long b) {
    while (b != 0) {
        long long temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

int dem( int x){
	int tong =0;
	while ( x!=0){
		tong += x%10;
		x = x/10;
	}
	return tong;
}

int main(){
	cin>>a>>b;
	int x= gcd(a,b);
	
	int res=-1000000;
	for ( int i=1; x>= i*i ; i++  ){
		if ( x%i==0){
			res= max( res, dem(i));
		} 
		if ( i!= (x/i)){
			res= max( res, dem(x/i));
		}
	}
	cout<<res<<endl;
}
'''



# bài 2:
'''
# include <bits/stdc++.h>
using namespace std;

int k,a,b;

int res;


bool check( int x){
	for ( int i=2; i<= k; i++){
		while ( x%i==0){
			x/=i;
		}
	}
	return ( x==1);
}

int main(){
	cin>>k>>a>>b;
	for ( int i=a; i<= b; i++){
		if (check(i)){
			res+=1;
		}
	}
	cout<<res<<endl;
}

'''

# 