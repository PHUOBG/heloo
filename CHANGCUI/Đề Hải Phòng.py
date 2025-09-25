# bài 1:

'''   
# include <bits/stdc++.h>
using namespace std;

# define int long long

int l,r,a,b;

signed main(){
	cin>> l>>r>>a>>b;
	
	int x= l/a;
	int x1= r/a;
	
	int hehe= x1- x;
	
	int y= l/b;
	int y2= r/b;
	
	int kaka= y2-y;
	
	cout<< hehe+kaka<<endl;
}
'''


# bài 2:
''' 
s= input()

dem=0
for i in range(0, len(s)):
    if (s[i]=='1'):
        x1= i
        break

for i in range( len(s)-1,0,-1):
    if (s[i]=='1'):
        x2= i
        break
for i in range( x1, x2+1):
    if ( s[i]=='0'):
        dem+=1
print(dem)

'''


# bài 3:
''' 
# include<bits/stdc++.h>
using namespace std;

int n;
int a[1000001];
int f[1000001];


int main(){
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
	}
	sort(f, f+n+1);
	cout<< abs(f[0]- f[n])<<endl;
}
''' 


# code chuẩn :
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


# bài 4:

''' 
# include <bits/stdc++.h>
using namespace std;

int n,m;
vector<int> x;  // khoang cach tu moi ngoi nha den dau xom
int s=1e8;
vector<int> cam;

void floyd(){
	
	int ma=0;
	
	
	// duyt tat ca cac ngoi nha
	for ( int i=1; i<= n; i++){
		int mi= 1e8;
		for ( int j=0; j< m; j++){
			// duyt tat ca cac vi tri dat cam
			
			
			
			mi= min( mi, abs( cam[j]- x[i]));
		}
		
		ma= max( ma, mi);  // tai nha x[i-1] thi dat cam o dau gan nhat
	}
	
	s= min( s, ma);
}


void Try(int i){
	
	// neu da chon du m vi tri dat cam
	if ( cam.size()==m){
		// thi tinh s
		floyd();
		return ;
	}	
	
	// duyt  tu i -> n de chon vi tri cam tiep theo
	for ( int j=i; j<=n; j++){
		cam.push_back(x[j]);
		Try(j+1);
		cam.pop_back();
	}
	
}


int main(){

	cin>> n>> m;
	x.resize(n+1);
	for ( int i=1; i<= n; i++){
		cin>> x[i];
	}
	
	sort( x.begin()+1, x.end());
	
	
	Try(1);
	cout<<s<<endl;

	
	
}

'''
