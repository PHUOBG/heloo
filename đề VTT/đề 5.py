# bài 1:

'''    
# include <bits/stdc++.h>
using namespace std;

int a,b;



int main(){
	cin>> a>>b;
	
	 
	if ( 6<=a  &&  a<= 12   &&  6<=b  &&  b<= 12    ){
		if ( b-a<= 4 ){
			cout<< ( b-a)* 6<<endl;
		}else{
			cout<< ( ( b-a) /4 )*3 + (   ( b-a)-   (  ( b-a) /4 )  )*4   * 6   ;  
		}
	}else{
		
		int res=0;
		if (6<=a  &&  a<=12   &&  12<=b  &&  b<=22  ){
			if ( 12-a <= 4){
				res+= ( 12-a)* 6;
			}else{
				res+= ( ( 12-a) /4 )*3 + (   ( 12-a)-   (  ( 12-a) /4 )  )*4    * 6   ;
			}
			
			if ( b-12<= 4){
				res+= ( b-12)* 10;
			}else{
				res+= ( ( b-12) /4 )*5 + (   ( b-12)-   (  ( b-12) /4 )  )*4    * 10   ;
			}
			
			
			cout<< res<<endl;
		}
		
		
		if (  12<=a  &&  a<=22   &&  12<=b  &&  b<=22  ){
			if ( b-a<= 4 ){
				cout<< ( b-a)* 10<<endl;
			}else{
				cout<< ( ( b-a) /4 )*5 + (   ( b-a)-   ((( b-a) /4 )*4)  )   * 10;
			}
		}
		
		
	}
}

'''

# bài 2:

'''   # include <bits/stdc++.h>
using namespace std;

int a,b,c;


int main(){
	cin>>a>>b>>c;
	
	
	cout<<  ( b-(b/c)  )  -   ( a-(a/c)  )  <<endl;
}
'''

# bài 3:

'''      
# include <bits/stdc++.h>
using namespace std;


int l,r;

int main(){
	cin>> l>>r;
	
	
	vector<int> C(3000001, 1);
	
	for ( int i=2; i<= sqrt( 3000001);   i++){
		for ( int j= i*i;  j<= 3000001; j+= i){
			C[j]+= i;
			if ( i*i!= j){
				C[j]+= j/i;
			}
		}
	}
	
	int dem=0;
	for ( int i=l; i<= r; i++){
		
		if ( C[i]> i){
			dem+=1;
		}
	}
	
	
	cout<< dem<<endl;
}

'''


# bài 4:


'''# include <bits/stdc++.h>
using namespace std;

int n;
int a[500001];
int f[500001];
map<int,int> m;


int main(){
	
	cin>>n;
	for ( int i=1; i<= n; i++){
		
		cin>> a[i];
		m[a[i]]=-1;
		f[i]= f[i-1]+ a[i];
	}
	
	
	int res=-1e8;
	for ( int i=1; i<= n; i++){
		if ( m[a[i]]!=-1){
			res= max( res, f[i]  -f[m[a[i]] -1 ]  );
		}else{
			m[a[i]]= i;
		}
	}
	
	cout<< res<<endl;
	
	
}
'''



