##################################### Tối ưa bằng math ###########################




# 1. PHÂN TÍCH THỪA SỐ NGUYÊN TỐ CHUẨN ( NỀN )
'''  
# include <bits/stdc++.h>
using namespace std;

int n;

int main(){
	
	cin>> n;
	
	
	for ( int i=2; i<=  sqrt( n);  i++){
		while ( n%i==0){
			n/=i;
			cout<< i<<endl;
			
		}
	}
	if ( n>1){
		cout<< n;
	}
		
}
'''




# 2. Tất cả về số nguyên tố cùng nhau

# Định nghĩa hai số nguyên tố cùng nhau : Là hai số có UCLN= 1; vd ( 2;5) ( 3;8)


# +  đếm từ 1->n có bao nhiêu cặp số (n,i) là số nguyên tố cùng nhau
#  N = 60 = 2^2 * 3^1 * 5^1 
# => Φ(60) = 60 * (1 - 1/2) * (1 - 1/3) * (1 - 1/5) = 16
  
# ----> 60/1  - 60 /2  -----> phân tích thừa số nguyên tố
'''
#include <bits/stdc++.h>
using namespace std;

int main(){
	int n;
	cin>>n;
	int res=n;
	for (int i=2; i<= sqrt(n); i++){
		if (n%i==0){
			res= res- res/i ;
			while (n%i==0){
				n/=i;
			}
		}
	}
	if (n>1){
		res=res -res/n;
	}
	cout<<res;
}
'''

# ++++++ tính số lượng số nguyên tố cùng nhau từ 1-> n






# 3.  Công thức cần

# Tổng của cấp số cộng: n/2 *(2*u1+(n-1)*d) hoặc n/2 *(u1+un)
# Tổng của cấp số nhân: u1*(q^n-1) / q-1

# tìm gcd

'''
# include <bits/stdc++.h>
using namespace std;


int gcd( int a, int b){
	while ( b!=0){
		int temp=b;
		b= a%b;
		a= temp;
	}
	return a;
}


int main(){
	
	cout<< gcd(6,3);
}
'''

# Dấu hiệu chia hết: (Nội dung bổ sung):
# 	Dấu hiệu chia hết cho 2: Chữ số tận cùng là các số chẵn: { 0; 2; 4; 6; 8 }.
# 	Dấu hiệu chia hết cho 3: Tổng các chữ số chia hết cho 3.
# 	Dấu hiệu chia hết cho 5: Chữ số tận cùng là 0 hoặc 5.







# 4. Công thức legendre

# + N chia kết cho p^k -> tìm k lớn nhất 
# Ví dụ N = 35 và p = 3 
# thì bậc của 3 trong 35! = 35 / 3 + 35 / 9 + 35 / 27 = 11 + 3 + 1 = 15


'''# include <bits/stdc++.h>
using namespace std;


int main(){
	
	
	int n,p;
	cin>>n>> p;
	
	int res=0;
	for ( int i=p; i<= n; i*= p){
		res+= n/i;
		
	}
	
	cout<< res;
}
'''


# 5. Liên quan đến ước



# +++++++++++++++++ Đếm số lượng
# ví dụ 12= 2^2*3
# có số ước là (1,2,3,4,6,12)-> (2+1)*(1+1) = 6


'''   
# include <bits/stdc++.h>
using namespace std;


int main(){
	
	int n;
	cin>> n;
	
	int res=1;
	for ( int i=2 ; i<=  sqrt( n); i++){
		
		int dem=0;
		while ( n%i==0){
			
			n/= i;
			dem+=1;
		}
		if ( dem!=0){
			res*= ( dem+1);
		}
		
	}	
	if ( n>1){
		res*= ( 1+1);
	}
	
	cout<< res;


}
'''
# đếm số lượng bằng F[n]

'''

# include <bits/stdc++.h>
using namespace std;

int main(){
	
	vector< int> f( 1000001, 0);
	
	for ( int i=1; i*i<= 1000001; i++){
		f[i*i]=1;
		for ( int j= i+1; i*j<= 1000001; j++){
			f[i*j]+=2;
		}
	}
	
	cout<< f[12];
	
	
}
'''




# +++++++++++++++++++++++  Tính tổng các ước
# 12 = 2^2. 3
#->  ((2^3-1)/ 2-1) *  ( (3^2-1/ (3-1))) =28



'''  
# include <bits/stdc++.h>
using namespace std;


int main(){
	
	int n;
	cin>> n;
	
	int res=1;
	
	for ( int i=2; i<= sqrt( n); i++){
		
		int dem=0;
		while ( n%i==0){
			
			n/=i;
			dem+=1;
		}
		
		res*= ( (pow( i, (dem+1) )  -1) /   (i-1)   );
	} 
	
	
	if ( n>1){
		res*= ( (pow( n, 1+1 )  -1 )/   (n-1)   )  ;
	}
	
	cout<< res<<endl;

}
'''


############# Theo cách C[x]  -> không tính n, C[12]= 16

'''
# include <bits/stdc++.h>
using namespace std;
int main(){
	
	vector< int> C(1000001, 1);
	for ( int i=2; i<= sqrt( 1000001);  i++){
		for ( int j= i*i; j<= 1000001; j+=i){
			C[j]+=i;
			if ( i*i  != j){
				C[j]+= j/i;
			}
		}
	}

	
	int n;
	cin>> n;
	
	
	
	cout<< C[12]<<endl;
}
'''



# 6. Liên quan đến thừa số nguyên tố 


# ++++++++++++++ Tổng các thừa số nguyên tố khác nhau

'''    
#include <bits/stdc++.h>
using namespace std;

int main(){
	vector< int> f( 1001, 0);
	for (int i=2; i<=1001; i++){
		if (f[i]==0)
			for ( int j=1; i*j<=1001; j++){
				f[i*j]+=i;
			}
		
	}
	cout<<f[20];
}
'''



# 7. Các kĩ thuật khác


# MOD cho số âm  ( a %k +k  )



# 8. Sàng nguyên tố



'''  
#include <bits/stdc++.h>
using namespace std;

int main(){
	
	vector<int> prime( 1001, 1);
	
	
	prime[1]=0;
	
	for ( int i=2; i*i<= 1001; i++){
		if ( prime[i]==1){
			for ( int j= i*i; j<= 1001; j+=i){
				prime[j]=0;
			}
		}
	}
}

'''

