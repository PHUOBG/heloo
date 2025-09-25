# include <bits/stdc++.h>
using namespace std;


int a[13];
int n,ka;
int b[13];
int ma= 0;
int dem=0;

bool hehe( int a[13], int b[13]){
	for ( int i=1; i<= ma; i++){
		if ( a[i]!= b[i]){
			return false;
		}
	}
	return true;
}

bool check( int i, int k){
    for ( int j=1; j<k; j++){
        if ( b[j]== i){
            return false;
        }
    }
    return true;
}


void hoanvi( int k){

    if ( k == ma+1){
    	dem+=1;
    	
    	if ( hehe(a,b)){
    		cout<< dem<<endl;
		}
        if ( dem== ka){
        	for ( int i=1; i<= ma; i++){
        		cout<< b[i]<<" ";
			}
			cout<< endl;
		}

    }else{
        for (int i = 1; i<= ma; i++){
            if ( check( i, k)){
                b[k]=i;
                hoanvi(k+1);
            }
        }
    }

}


int main(){
	
	ios_base::sync_with_stdio(false);
	cin.tie(NULL);
	cout.tie(NULL);
	
    cin>> n;

    for ( int i=1; i<= n; i++){
        cin>> a[i];
        ma= max( ma, a[i]);

    }
    cin>> ka;
	hoanvi(1);
  











}



#################



