#  TỔNG LÝ THUYẾT BALO

# Balo cơ bản nhất:  Giới hạn n*S <= 10^7 ( 10^m x 10^n   = 10^ ( m+m))

# CÁC DẠNG BALO:


# f[i][j] là giá trị lớn nhất mà phần cân nặng j của cái túi chứa đc khi xét tới vật i

# cái túi chia làm 3 dạng + 1, chọn 1 lần hoặc hữu hạn lần 
#                         + 2, chọn vô hạn lần ko tính hoán vị
#                         + 3, chọn vô hạn lần tính hoán vị 
                        
                        
# + DẠNG 1: chọn 1 lần hoặc hữu hạn lần

#       ( cái túi cơ bản)
       
#        for ( 1-> n):
#            for (1-> s):
#                f[i][j]= max ( f[i-1][j], f[i-1][ j-w[i]] + v[i])  



# + DẠNG 2: chọn vô hạn lần không  tính hoán hoán vị

#        for i ( 1-> n):
#            for j (s-> a[i]): // chỉ lay ngang a[i]: ko tính hoan vị
#            f[j]= f[j-a[i]]


# hoặc a[i]-> s

# + Dạng 3: chọn vô hạn lần tính  luôn cả hoán vị

#       for i ( 1-> s):
#           for j ( 1-> n):
#               f[i]= f[i- a[j]]

                
               
# code mẫu 2D


''' 
#include <bits/stdc++.h>
using namespace std;

int w[10001], v[10001], dp[10001][1001];

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n, m;
    cin >> n >> m;
    
    for (int i = 1; i <= n; i++) {
        cin >> w[i] >> v[i];
    }
    
    for (int i = 1; i <= n; i++) {
        for (int j = 0; j <= m; j++) {
            if (j >= w[i]) {
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - w[i]] + v[i]);
            } else {
                dp[i][j] = dp[i - 1][j];
            }
        }
    }
    
    cout << dp[n][m] << endl;
    
    vector<int> temp;
    int i = n;
    while (i > 0) {
        if (dp[i][m] != dp[i - 1][m]) {
            temp.push_back(v[i]); 
            m -= w[i];
        }
        i -= 1;
    }
    
    for (int i = 0; i < temp.size(); i++) {
        cout << temp[i] << endl;
    }
	    
    return 0;
}
'''


# https://cses.fi/problemset/task/1635

'''  # include <bits/stdc++.h>
using namespace std;

int n,s;
int a[101];
int dp[10001];
// dp[i]: so cach tao so tien =i

int main(){
	
	cin>> n>>s ;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	dp[0]=1;
	for ( int i=1; i<= s; i++){
		for ( int j= 1; j<= n; j++){
			if ( a[j]<= i){
				dp[i] +=  dp[i-a[j]];  
			}
		}
	}
	
	cout<< dp[s]<<endl;
}
'''



# BALO BIẾN THỂ

# ĐỐI VỚI N BÌNH THƯỜNG CỠ 100, 10^3. 
# Wi CỰC LỚN CỠ 10^9 CÒN Vi THÌ CỠ 10^3

 
 
# CODE mẫu
'''     
# include <bits/stdc++.h>
using namespace std;

int n,W;

int v[101], w[101];

long long dp[101][100001];
int res;

signed main(){
	cin>>n>>W;
	
	for (int i=1; i<= n; i++){
		cin>> w[i]>> v[i];
	}
	
	for (int i=0; i<=n; i++){
		for (int j=0; j<=100000; j++){
			dp[i][j]= 1e18;
		}
	}
	
	dp[0][0]= 0;
	
	for (int i=1; i<= n; i++){
		for (int j=0; j<= 100000; j++){
			if (j>= v[i]){
				dp[i][j]= min(dp[i-1][j], dp[i-1][j-v[i]]+ w[i]);
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	for ( int i=0; i<= 100000; i++){
		if (dp[n][i]<= W){
			res= max(res, i);
		}
	}
	cout<<res<<endl;
	
	
	// Truy vet
	vector<int> temp;
	int i=n, j=res;
	while (i>0 && j>0){
		if (dp[i][j] != dp[i-1][j]) {
			temp.push_back(v[i]);
			j-=v[i];
		}
		i-=1;
	}
	for (int i=temp.size()-1; i>=0; i--){
		cout<<temp[i]<<endl;
	}
	return 0;
	
}
'''


# MITM


# N NHỎ <= 40 VÀ M CỰC LỚN CỰC LỚN; Vi VÀ Wi KHÔNG QUAN TRỌNG

# Lý thuyết

# Đây là một dạng balo: với giới hạn như sau: 
# N cực lớn ( 1<= N <= 40 )
# S CỰC CỰC LỚN 
# W và V cực lớn 1<= W <= 10^9; 1<= V <= 10^9



# Kỹ thuật MITM được mô tả như sau:

# Chia  phần tử thành  tập: Gồm (1-> n/2) và ( n/2-> n)
# Quay lui ở tập (1-> n/2) và lưu tổng của tất cả tập con vào mảng (tập con: 1,2,3-> 1,2; 1,3;...).
# Tương tự, quay lui ở tập ( n/2-> n).
#       -> Kích thước tối đa của mỗi tập là 2^k( với k=n/2) (cứ mỗi phần tử có 2 lựa chọn: chọn hoặc ko chọn)
# Bây giờ, ta cần kết hợp 2 mảng lại:
# Để tối ưu, ta sắp xếp mảng ( n/2-> n) trước.
# Sau đó, lặp qua từng phần tử của (1-> n/2), với mỗi phần tử,
# ta tìm kết quả phù hợp nhất bằng cách tìm kiếm nhị phân phần tử ở mảng (1-> n/2)
# trong mảng ( n/2-> n) 





# CODE MẪU
'''
# include <bits/stdc++.h>
using namespace std;

// M: giá tri cao nhât mà cân nang không vuot quá M
int n, M;
int w[41], v[41];

int sumVA[2000001];
int sumWA[2000001];
int sumVB[2000001];
int sumWB[2000001];

int cntA;
int cntB;
// bns
pair<int, int> B[2000001];
int maxVB[2000001];

int ma;// res

void TryA(int i, int tongv, int tongw){
    if(tongw > M){
        return;
    }

    if(i > n/2){
        cntA++;
        sumWA[cntA] = tongw;
        sumVA[cntA] = tongv;
        return;
    }

    TryA(i+1, tongv, tongw);
    TryA(i+1, tongv + v[i], tongw + w[i]);
}


void TryB( int i, int tongv, int tongw){
	if (tongw>M){
		return;
	}
	if (i>n){
		cntB++;
		B[cntB].first= tongw;
		B[cntB].second= tongv;
		return;
	}
	TryB( i+1, tongv, tongw);
	TryB(i+1, tongv+ v[i], tongw+ w[i]);
}

int main(){
	cin>>n>>M;
	
	for (int i=1; i<=n; i++){
		cin>> w[i]>> v[i];
	}
	// xu ly 2 phan mang
	TryA(1,0,0);
	TryB(n/2 +1,0,0);
	// bns
	sort(B+1, B+ cntB+1);
	
	for (int i=1;i<= cntB; i++){
		sumWB[i]=B[i].first; // lay w cua B cho vao sumWB
		maxVB[i]= max(maxVB[i-1], B[i].second); // lay max v dê bns
	}
	
	for (int i=1; i<= cntA; i++){
		int j= upper_bound( sumWB+1, sumWB+1+cntB, M- sumWA[i])- sumWB-1;
		// tim vi tri sumWB[i] dau tien sao cho sumWB[i] + sumWA[i]> M
		// -sumWB de lay vi tri trong mang sumWB vì upper_bound chi tra ve con tro nên
		// phai -sumWB moi ra phan tu thu i nao do
		//  upper này nó lay thg dau tien lon hon nên -1 de lay thg dau tien < =
		
		ma= max( ma, sumVA[i]+  maxVB[j]);
	}
	cout<<ma<<endl;
}

'''




# Cho mảng a gồm n số nguyên, đếm số lượng dãy con tăng có độ dài 3 .
# Giới hạn:
# 1<= n<=200
# 1<=ai<=10^9


'''    


# include <bits/stdc++.h>
using namespace std;

int n;
int a[2001];
int res;


int main() {
	cin>>n;
	for (int i=1; i<= n; i++){
		cin>>a[i];
	}
	

	for (int j=1; j<=n; j++){
		int dem1=0, dem2=0;
		for (int i=1; i<=j; i++){
			if (a[i]< a[j]){
				dem1+=1;
			}
		}
		for ( int k= j; k<=n;k++ ){
			if (a[k]> a[j]){
				dem2+=1;
			}
		}
		res+= dem1*dem2; 
	}
	cout<<res<<endl;
	

}
'''








# Cho mảng a gồm n số nguyên và số nguyên x.
# Ta cần tìm 4 vị trí phân biệt sao cho tổng giá trị ở 4 vị trí đó bằng x.

# Giới hạn:
# 1<= n<=1000
# 1<= x, ai<= 10^9
  
  
  
'''    
# include <bits/stdc++.h>
using namespace std;

int n, x;
int a[1005];


int main(){
	cin>>n>>x;
	
	for (int i=1;i<= n; i++){
		cin>>a[i];
	}
	
	map< int, pair<int,int> > mp;
// ai+aj+ak+al=x => ak+al= x- ai-aj


// tìm các cặp a[k]+ a[l]
	for (int i=1; i<=n; i++){
		for (int j=i+1; j<=n; j++){
			mp[a[i]+ a[j]]= make_pair(i,j);
		}
	}
 
// tìm x- a[i]- a[j], nếu có ak+al= x- ai-aj thỏa mãn thì in cả k và l
	for (int i=1; i<= n; i++){
		for (int j=i+1; j<=n; j++){
			int X= x- a[i]- a[j];
			if ( mp.count(X)) {
				pair< int,int> ar= mp[X];
				if ( j<ar.first){  // nếu k >j thì ok in ra
					cout<<i<<j<<ar.first<<ar.second<<endl;
					return 0;
				}
			}
		}
	}
}
'''




 


###################################### LUYỆN BÀI TẬP #############################################################




# FILE BALO 1


# bài 1:

'''
# include <bits/stdc++.h>
using namespace std;

int n;
int a[1001];
int dp[1001];

int main(){
	
	int tong=0;
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		tong+= a[i];
	}
	
	
	int s= (tong/2);
	dp[0]=1;
	for ( int i=1; i<= n; i++){
		for (int j=s; j>= a[i]; j--){
			dp[j]+= dp[j- a[i]]; 
			 
		}
	}
	
	for ( int i=s; i>= 0; i--){
		if (dp[i]){
			cout<< i<< ' '<<tong- i<<endl;
			break;
		}
	}
	
	
	
}

''' 
# bài 2:
'''   
# include <bits/stdc++.h>
using namespace std;

int n,s;
int a[1001];
int dp[1001];

int main(){
	cin>> n>>s;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	dp[0]=1;
	for ( int i=1; i<= n; i++){
		for ( int j= a[i]; j<=s ; j++){
			dp[j]  += dp[j-a[i]];
		}
	}
	
	cout<< dp[s]<<endl;
}
'''



# bài 3:
'''   
# include <bits/stdc++.h>
using namespace std;

int n;
pair<int,int> a[1001];
int f[1001]={0};


int main(){
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i].first>> a[i].second;
	}
	
	
	sort( a+1,a+n+1, greater<pair< int, int>  > ()  );  
	
	for ( int i=1; i<= n; i++){
		for ( int t= a[i].second;  t>= 0; t--){
			
			if ( f[t]==0){
				f[t]= a[i].first;
				break;
			}
		}
	}
	
	int res=0;
	for ( int i=0; i<= 1000; i++){
		res+=f[i];
	}
	
	cout<<res;
}
'''

#### LIST ẢNH######

# cái túi 1
'''   
# include <bits/stdc++.h>
using namespace std;

int n,s;
int w[101], v[101];
int dp[101][100001];

int main(){
	cin>> n>> s;
	
	for ( int i=1; i<= n; i++){
		cin>> w[i]>> v[i];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= s; j++){
			if ( j>= w[i]){
				dp[i][j]= max( dp[i-1][j], dp[i-1][ j-w[i]]+ v[i]);
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	cout<< dp[n][s]<<endl;
}
'''

# cái túi 2


'''   
# include <bits/stdc++.h>
using namespace std;

int n;
long long s;
int w[101], v[101];
long long dp[101][1001];  // balo 2-> dp- s và Vi
int res;


int main(){
	
	cin>> n>>s;
	
	for ( int i=1; i<= n; i++){
		cin>> w[i]>> v[i];
	}
	
	
	for ( int i=0; i<= n; i++){
		for ( int j=0; j<=1001; j++){
			dp[i][j]= 1e18;
		}
	}
	
	
	dp[0][0]=0;
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= 1001; j++){
			if ( j>= v[i]){
				dp[i][j]= min( dp[i-1][j],  dp[i-1][j-v[i]]+ w[i]);
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	
	//////
	for ( int i=0; i<= 1001; i++){
		if ( dp[n][i]<= s){
			res= max( res, i);
		}
	}
	/////
	
	
	
	cout<< res<<endl;
	
	vector< int> temp;
	int j=n; 
	int i=res;
	while ( i>0 && j<0){
		if ( dp[i][j]!= dp[i-1][j]){
			temp.push_back(v[i]);
			j-=w[i];
		}
		
		i-= 1;
	}
	
	for ( int i=temp.size()-1; i>=0; i--){
		cout<< temp[i]<<endl;
	}
	
	
	
	
	
	
	
	
}'''


# bài ngân hàng





'''

# include <bits/stdc++.h>
using namespace std;

int n;
pair<int,int> a[10001];
int dp[100001];
int main(){
	
	

	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i].first>> a[i].second;
	}
	
	
	sort(a+1, a+n+1, greater<pair<int, int> >  ());
	
	for ( int i=1; i<= n; i++){
		for (int j=a[i].second; j>= 0; j--){
			if (dp[j]==0){
				dp[j]= a[i].first;
				break;
			}
		}
	}
	
	int res=0;
	for ( int i= 0; i<= 10001;i++){
		res+= dp[i];
	}
	
	cout<< res<<endl;
	
}
'''


# bài kéo co
'''

# include <bits/stdc++.h>
using namespace std;

int n;
int a[101];
int dp[1001];
int main(){
	cin>> n;
	int tong=0;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		tong+=a[i];
	}
	
	int s= tong/2;
	
	dp[0]=1;
	
	for ( int i=1; i<= n; i++){
		for ( int j= s; j>= a[i]; j--){
			dp[j] += dp[j- a[i]];
		}
	}
	
	for ( int i=s; i>=0; i--){
		if ( dp[i]){
			cout<<i<< ' '<<tong-i<<endl;
			break;
		}
	}
}'''




############## bài lẻ tự tìm  ##############


# https://thptchuyen.ntucoder.net/Problem/Details/9878

'''     
# include <bits/stdc++.h>
using namespace std;

int n,s;
int w[101], v[101], a[101];

int dp[10001];

int main(){
	
	cin>> n>>s;
	
	for ( int i=1; i<= n; i++){
		cin>> w[i]>> v[i]>> a[i];
	}
	
	for ( int i=1; i<= n; i++){
		for ( int k=1; k<= a[i]; k++){
			for ( int j= s; j>= w[i]; j--){
				dp[j]= max( dp[j], dp[j- w[i]]+ v[i]);
			}
			
		}
	}

	
	cout<< dp[s]<<endl;
}
'''

#  https://thptchuyen.ntucoder.net/Problem/Details/9878
'''  
# include <bits/stdc++.h>
using namespace std;

const int MOD=1e9+7;
int n,s;
int a[101];
int dp[1000001];

int main(){
	cin>> n>>s;
	for ( int  i=1 ; i<= n; i++){
		cin>> a[i];
	}
	
	dp[0]=1;
	for ( int i=1; i<= n; i++){
		for ( int j= a[i]; j<= s; j++){
			dp[j] += dp[j-a[i]]  ;
			dp[j]%= MOD;
		}
	}
	
	cout<< dp[s];
}
'''


#  https://cses.fi/problemset/task/1633/
'''     
# include <bits/stdc++.h>
using namespace std;

const int MOD=1e9+7;
int s;
int dp[1000001];

int main(){
	cin>> s;
	
	
	dp[0]=1;
	for ( int i=1; i<=s ; i++){
		for ( int j=1; j<= 6; j++){
			if ( i-j>=0){
				dp[i] += dp[i-j]  ;
				dp[i] %= MOD;
			}
		
		}
	}
	
	cout<< dp[s];
}
'''