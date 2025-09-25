# LÝ thuyết

# Công thức thiết lập mảng F:  
#  F[i][j]= F[i-1][j]+ F[i][j-1] - F[i-1][j-1]+ a[i][j]
# vd: F(2)(2)= F(1)(2)+ F(2)(1)- F(1)(1)+ a(2)(2)
# Chú ý:  1 2 3 4 5
#         6 7 8 9 10
#         1 8 4 7 2
# F(2)(2)= 1 2  # hàng 2 trở lên (2->1), cột 2 trở lui( 2->1)
#          6 7
# F(1)(2)= 1 2 # hàng 1 trở lên( 1->0 ), cột 2 trở lui( 2-> 1)
# ......... Tương tự.............

# Công thức truy vấn với ( x,y ) và ( p, q):
# Ví dụ ô ở giữa cần tính là : 1 2
#                              3 4
# thì tọa độ 1= (x,y) tọa độ 4= (q,p)
# còn công thức suy ra như sau
#
# 1 2 3 4
# 5 6_7 8
# 9 1_3 4
# 0 2 8 2
#
# ô cần tính là 6_7
#               1_3
#
# Công thức :  F[p][q]- F[x-1][q]- F[p][y-1]+ F[x-1][y-1]
# Chú ý:  
#          1 2 3
# F(p)(q)= 5 6_7
#          9 1_3
# F(x-1)(q)= 1 2 3
# F(p)(y-1)= 1
#            5
#            9
# F(x-1)(y-1)= 1
#
# https://thptchuyen.ntucoder.net/Problem/Details/4502
'''
#include <bits/stdc++.h>
using namespace std;

int F[201][201], a[201][201];
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    
    int m,n,t;
    cin>>m>>n>>t;
    for (int i=1; i<=n; i++){
    	for ( int j=1; j<=m; j++){
    		cin>>a[i][j];
		}
	}
    
    
	
	for (int i=1; i<=n; i++){
    	for ( int j=1; j<=m; j++){
    		F[i][j]= F[i-1][j]+ F[i][j-1] - F[i-1][j-1]+ a[i][j];
		}
	}
	 
	
	for (int i=1; i<= t; i++){
    	int x,y,p,q;
    	cin>> x>>y>>p>>q;
    	cout<< F[p][q]- F[x-1][q]- F[p][y-1]+ F[x-1][y-1]<<endl;
	}
	
	return 0;
    
}
'''


'''   
# include<bits/stdc++.h>
using namespace std;



int f[201][201], a[201][201];

int main(){
	
	int m,n,t;
	
	cin>> m>>n>>t;
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= m; j++){
			
			cin>> a[i][j];
		}
	}
	
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= m; j++){
			f[i][j]= f[i-1][j]+ f[i][j-1]- f[i-1][j-1]+ a[i][j];
		}
	}
	
	for ( int i=1; i<= t; i++){
		
		int x,y,p,q;
		
		cin>> x>>y>>p>>q;
		
		cout<< f[p][q]- f[x-1][q]- f[p][y-1]+ f[x-1][y-1]<<endl;
	}
}
'''

# https://cses.fi/problemset/task/1652
'''
# include <bits/stdc++.h>
using namespace std;
int a[1001][1001], F[1001][1001];

int main(){
	int n,p;
	cin>>n>>p;
	char kaka;
	for (int i=1;i<=n;i++){
		for (int j=1;j<=n; j++){
			cin>> kaka;
			if ( kaka=='*'){
				a[i][j]=1;
			}else{
				a[i][j]=0;
			}
		}
	}
	// tinh prefixsum cua a
	for (int i=1; i<= n; i++){
		for (int j=1; j<=n; j++){
			F[i][j]= F[i-1][j] + F[i][j-1]- F[i-1][j-1]+ a[i][j];
	
		}
	}
	
	for (int i=1;i<= p; i++){
		int v1, x1, v2, x2;
		cin>> v1>>x1>> v2>>x2;
		cout<< F[v2][x2]- F[v1-1][x2] -F[v2][x1-1]+ F[v1-1][x1-1]<<endl;
	}
	return 0;
	
	
	
}
'''
# 