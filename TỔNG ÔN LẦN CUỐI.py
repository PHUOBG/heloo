######################################### XÂU ########################################


# tìm xâu đối xứng dài nhất
'''# include <bits/stdc++.h>
using namespace std;


string s;
bool f[1001][1001];


int main(){
	cin>> s;
	int n= s.size();
	
	
	s=" "+s;
	
	for ( int i=1;i<= n; i++){
		f[i][i]= true;
	}
	for ( int i=1; i<= n; i++){
		if ( s[i]== s[i+1]){
			f[i][i+1]= true;
		}
	}
	
	
	for ( int k=2; k<= n; k++){
		for ( int i =  1; i<= n-k; i++  ){
			int j= i+k;
			
			f[i][j]= f[i+1][ j-1]  && ( s[i]== s[j]);
		}
	}
	
	
	int res=0;
	
	for ( int i=1; i<=n; i++){
		for ( int j=1; j<=n; j++){
			if ( f[i][j]){  // tra ve true
				res= max( res, j-i+1);
			}
		}
	}
	
	
	cout<< res<<endl;
	
}'''

# số lần cắt để chia sâu s thành xâu đối xứng
'''
#include <bits/stdc++.h>
using namespace std;

string s;
int f[1001];

bool check(int i, int j) {
    while (i < j) {
        if (s[i] != s[j]) {
            return false;
        }
        i++;
        j--;
    }
    return true;
}

int main() {
    cin >> s;
    
    int n = s.size();
    
    fill(f, f + n + 1, 1e8);
    f[0] = -1; // nho nhat

    for (int i = 0; i < n; i++) {
        for (int j = i; j >= 0; j--) {
            if (check(j, i)) {
                f[i + 1] = min(f[i + 1], f[j] + 1);
            }
        }
    }

    cout << f[n] << endl;

    return 0;
'''
# số từ cần thêm để thành xâu đối xứng


'''# include <bits/stdc++.h>
using namespace std;


string s;

int f[1001][1001];

int main(){
	
	cin>> s;
	
	int n= s.size();
	
	// i-> i
	
	for ( int i=0; i<n; i++){
		f[i][i]= 0;
	}
	
	for ( int k=2; k<= n; k++){
		for ( int i=0; i<= n -k ;i++ ){ // <=
			int j=i+k-1;
			
			if ( s[i]== s[j]){
				f[i][j]= f[i+1][j-1]; 
			}else{
				f[i][j]= min( f[i+1][j], f[i][j-1] ) + 1 ;
			}
		}
	}
	
	cout<<  f[0][ n-1]<< endl;
	
}
'''

# Các hàm xử lý xâu cơ bản trogn C++


'''
+ push_back() -------> char

+ pop_back()

+ append() ---------> push_back STRING

+ insert()  ------> s.insert(0, "sss");
	
+ erase() -----> 	s.erase(0,2);   -> xóa 2 ký tự từ vị trí 0

+substr-----> string k= s.substr(0,2)  ---> lấy 2 ký tự từ vị trí 0

+ find -----> thấy trả về vị trí, không thấy trả về string::npos 

string:npos
'''


# chuyển string sang int:   int num = stoi(str)


# chuyển int sang string:  to_string(n)


# chuyển char sang int : char-'0'




# Kiểm tra số, xâu:

# isdigit(s) -> số
# isalpha(s) -> chữ


# Công thức ficbonaci    f[i]= f[i-1] + f[i-2]

############################################# THAM LAM #####################################

#   https://thptchuyen.ntucoder.net/Problem/Details/7038

'''# include <bits/stdc++.h>
using namespace std;


string s;

int main(){
	
	cin>> s;

	int n= s.size();
	int a[n+1];
	for ( int i=0; i<= n; i++){
		a[i]=0;
	}
	for ( int i=0; i<n  ; i++){
		
		if (s[i]=='<'){
			a[i+1]= a[i]+1;
		}
		
	
	for ( int i=n-1; i>=0; i--){
		if ( s[i]=='>'){
			a[i]= max( a[i], a[i+1]+1);
		}
	}

	}	
	int tong=0;
	for ( int i=0; i<= n; i++){
		tong+=a[i];
	}
	cout<< tong;
	
	
	
}'''


######################################### SỐ HỌC#################################



# Số nguyên tố cùng nhau: là hai số có UCLN là 1
# đếm số lượng
'''
N= 60  = 2^2 * 3^1 * 5^1 
=>   60* (1-1/2) *( 1- 1/3)* (1- 1/5)
'''






# tìm GCD
'''# include<bits/stdc++.h>
using namespace std;


int main(){
	int a,b;
	
	cin>> a>>b;
	
	while ( b!=0){
		int temp= b;
		b=a%b;
		a= temp;
	}
	
	cout<< a<<endl;
}'''








# công thức legend
# + N chia kết cho p^k -> tìm k lớn nhất 
# Ví dụ N = 35 và p = 3 
#  35 / 3 + 35 / 9 + 35 / 27 = 11 + 3 + 1 = 15





# ƯỚC

#-------> đếm số lượng

'''
12= 2^2*3
( 2+1)*(1+1)
'''
# bằng f[n]
''' 
for ( int i=1; i*i<= 1001; i++){
	f[i*i]=1;
	for ( int j= i+1; i*j<= 1001; j++){
		f[i*j]+=2;
	}
}
'''

# ------> tính tổng
'''     
# 12 = 2^2. 3
#->  ((2^3-1)/ 2-1) *  ( (3^2-1/ (3-1))) =28
'''
# bằng c[n]
'''
vector< int> C(1000001, 1);
for ( int i=2; i<= sqrt( 1000001);  i++){
	for ( int j= i*i; j<= 1000001; j+=i){
		C[j]+=i;
		if ( i*i  != j){
			C[j]+= j/i;
		}
	}
}
'''

# Sàng nguyên tố
'''
vector<int> prime( 1001, 1);
prime[1]=0;	
for ( int i=2; i*i<= 1001; i++){
	if ( prime[i]==1){
		for ( int j= i*i; j<= 1001; j+=i){
			prime[j]=0;
		}	
 	}
}
'''

# 

# MOD số âm  ( a%k  +k )

# Dấu hiệu chia hết: 
#  2: Chữ số tận cùng là các số chẵn: { 0; 2; 4; 6; 8 }.
#  3: Tổng các chữ số chia hết cho 3.
#  5: Chữ số tận cùng là 0 hoặc 5.


# Tổng của cấp số cộng: n/2 *(2*u1+(n-1)*d) hoặc n/2 *(u1+un)
# Tổng của cấp số nhân: u1*(q^n-1) / q-1





####################################### QUAY LUi ####################################


# Hoán vị

'''


#include<bits/stdc++.h>
using namespace std;

int n;
vector<int> a(1001, 0);

bool check(int i, int k) {
    for (int j = 1; j < k; j++) {
        if (a[j] == i) {
            return false;
        }
    }
    return true;
}

void hv(int k) {
    if (k == n + 1) { 
        for (int i = 1; i <= n; i++) {
            cout << a[i] << " ";
        }
        cout << endl;
    } else {
        for (int i = 1; i <= n; i++) {
            if (check(i, k)) {
                a[k] = i;
                hv(k + 1);
            }
        }
    }
}

int main() {
    n = 2;
    hv(1); 
    return 0;
}



'''
# Tổ hợp chập

'''# include <bits/stdc++.h>
using namespace std;

vector< int> b;
int n,k;
int a[10001];
void tohop( int l, int k){
	
	if ( k== 0){
		for ( auto x: b){
			cout<< x;
		}
		cout<< endl;
		return;
	}else{
		for ( int i=l; i< n; i++){
			b.push_back(a[i]);
			tohop(i+1, k-1);
			b.pop_back();
		}
	}
}


int main(){
	

	
	cin>> n>>k;
	
	for ( int i=0; i< n; i++){
		cin>> a[i];
	}
	tohop(0,k);
}'''


''''# include <bits/stdc++.h>
using namespace std;



int a[2]={'b','w'};
int n;
char b[101];


void sinh( int k){
	if ( k==n){
		for ( int i=0; i< n; i++){
			cout<<  b[i]<<" ";
		}
		cout<< endl;
	}else{
		for ( int i=0; i< 2; i++){
			b[k]= a[i];
			sinh( k+1);
		}
	}
}

int main(){
	cin>> n;
	
	sinh(0);
	
}'''



######################################## QUY HOẠCH ĐỘNG ########################



# bài toán đồng xu
'''
# include <bits/stdc++.h>
using namespace std;


int main(){
	
	
	
	int n,s;
	cin>> n>> s;
	int a[1001];
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	vector< int> dp(s+1, 1e8);
	dp[0]=0;
	
	
	for ( int i=1; i<= n; i++){
		for ( int j= a[i]; j<= s; j++){
			dp[j]= min( dp[j], dp[ j- a[i]]  +1  );

		}
		
	}
	
	cout<< dp[s]<<endl;
	
	
	
}
'''


# đường đi trên lưới
# # https://thptchuyen.ntucoder.net/Problem/Details/4668
'''
#include <bits/stdc++.h>
using namespace std;

int dp[501][501];
int a[501][501];

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int m, n;
    cin >> m >> n;
    
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            cin >> a[i][j];
        }
    }
// buoc co so
    dp[1][1] = a[1][1];  
    for (int j = 2; j <= n; j++) {
        dp[1][j] = dp[1][j-1] + a[1][j];
    }
    for (int i = 2; i <= m; i++) {
        dp[i][1] = dp[i-1][1] + a[i][1];
    }

    for (int i = 2; i <= m; i++) {
        for (int j = 2; j <= n; j++) {
            dp[i][j] = max(dp[i-1][j], dp[i][j-1]) + a[i][j];
        }
    }
    
    cout << dp[m][n] << endl;
    return 0;
}
'''

# Xâu con chung dài nhất

'''# include <bits/stdc++.h>
using namespace std;

string s,t;
int f[1001][1001];

int main(){
	cin>> s>>t;
	
	
	int n=s.size();
	int m= t.size();
	
	
	for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			if ( s[i-1]== t[j-1]){
				
				f[i][j]= f[i-1][j-1]+1;
			}else{
				f[i][j]= max( f[i-1][j], f[i][j-1])  ;
			}
		}
	}
	
	string res;
	
	for ( int x=n, y=m;  x>0 && y>0 ;){
		
		if ( s[x]== t[y]){
			res+= s[x-1];
			x-=1;
			y-=1;
		}else{
			if ( f[x-1][y]> f[x][y-1]){
				x-=1;
			}else{
				y-=1;
			}
		}
		
	}
	
	reverse( res.begin(), res.end());
	
	cout<< res;
	cout<< f[n][n];
	
}'''




# Dãy con tăng dài nhất

'''# include <bits/stdc++.h>
using namespace std;

int n;
int a[1001];
int f[1001];
int main(){
	
	cin>> n;
	for ( int i=1; i<= n; i++){
		cin>> a[i];
	}
	
	int res=0;
	for (int i=1; i<= n; i++){
		for ( int j=0; j<= i; j++){
			if ( a[i]> a[j]){
				f[i]= max( f[i], f[j]+1);
			}
		}
		res= max( res, f[i]);
	}

	cout<<  res<<endl;
	
	
	
	
}
'''
#-----------------> tối ưa cho trường hợp > 10^3
'''# include <bits/stdc++.h>
using namespace std;


int n;
int a[1001];

i
int main(){
	cin>> n;
	for ( int i=0; i< n; i++){
		cin>> a[i];
	}
	
	
	vector< int> b(1001, 1e8);
	int ma=0;
 
	for ( int i=0; i< n; i++){
		int x= lower_bound( b.begin(), b.end()+ ma+1, a[i])- b.begin();
		if ( x== ma){
			ma+=1;
		}
		
		b[x]= a[i];
		
	}
	
	cout<< ma<<endl;
	
}'''



########### BALO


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

              
 # balo thuần túy:
'''# include <bits/stdc++.h>
using namespace std;


int n,s;
int w[1001],v[1001];
int dp[1001][1001];

int main(){
	
	
	cin>> n>>s;
	
	for ( int i=1; i<=n; i++   ){
		cin>> w[i]>> v[i];
	}
	
	
	for( int i=1; i<= n; i++){
		for ( int j=0; j<= s; j++){
			if ( j>= w[i]){
				dp[i][j]= max( dp[i-1][j], dp[ i-1][ j-w[i]]  + v[i]  );
			}else{
				dp[i][j]= dp[i-1][j];
			}
		}
	}
	
	cout<< dp[n][s]<<endl;
	
	
	
	int i= n;
	
	vector< int> temp;
	while ( i>0){
		
		if ( dp[i][s]!= dp[i-1][s]){
			temp.push_back( v[i]);
			s-=w[i];
		}
		i-=1;
		
	}
	
	for ( auto x: temp){
		cout<< x<<" ";
	}
	
	
	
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

##############  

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

# ################################  PREFIXSUM  ######################

# 2D
# Cho t truy vấn có dạng x y p q, với mỗi truy
# vấn, in ra tổng các số trong bảng chữ nhật con có hai góc đối diện là ô (x, y) và
# ô (p, q).

'''

F[i][j]= F[i-1][j]+ F[i][j-1] - F[i-1][j-1]+ a[i][j];


cout<< F[p][q]- F[x-1][q]- F[p][y-1]+ F[x-1][y-1]<<endl;
'''


####################################  takenote ###########################


# sắp xếp giảm dần
'''
Dòng mã sort(t + 1, t + n + 1, greater<int>())
greater<int>()
'''


# Tìm kiếm nhị phân
# BNS
'''
//Cú pháp áp dụng với mảng a[] 
binary_search(a + L, a + R + 1, x)

//Cú pháp áp dụng với vector
binary_search(v.begin() + L, v.begin() + R + 1, x)
'''
### -> trả về true, false  




# lower_bound
'''      
lower_bound(a, a + n, X)
 ->>>  trả về vị trí  = k-a , nếu ko trả về a+n với mảng


lower_bound(v.begin(), v.end(), X)
-->>>  còn với vector trả về vị trí đầu tiên >= giá trị cần tìm, nếu không tìm thấy, trả về x.end()
''' 
# upper_bound: khác lower_ bound là tìm giá trị nhỏ nhất > giá trị cần tìm



######################################## BNS ###########################


######################### IN RA L ######################



	# 	if (check( mid) >= n){
	# 		r= mid-1;
	# 	}else{
	# 		l= mid+1;
	# 	}
	# }
	
	# return l;
 


# Tìm kím nhị phân số thực
# 1E-10  -> 0
# mid = (l + r) / 2.0;
# int -> double



#  KADANE : tìm  tổng dãy con có tổng lớn nhất
'''   
# include <bits/stdc++.h>
using namespace std;


int n;
int a[1001],f[1001];


int main(){
	
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
	}
	
	int mi=1e8, ma= -1e8;
	
	for ( int i=1; i<= n; i++){
		
		ma=max( { ma, f[i]- mi, a[i] });
		mi= min(f[i], mi);
		
	}
	
	cout<< ma;
}
'''


###################################### ĐỒ THỊ ###########################################



#  CẦU: Khi xóa đường đó thì tăng thành phân liên thông

'''
# include <bits/stdc++.h>
using namespace std;

int n,m; // dinh, canh

int tplt, tplt2;

int cau;


vector<int> adj[1001];
bool visited[1001];


// bfs bo qua dinh x va y
void BFS(int u, int x, int y){
	visited[u]= true;
	queue<int> q;
	q.push(u);
	
	while (!q.empty()){
		int u= q.front();
		q.pop();
		for (int v: adj[u]){
			if (  ( u==x && v==y)  || ( u==y && v==x)  ){
				continue;
			}
			if (visited[v]== false){
				q.push(v);
				visited[v]= true;
			}
		}
	}
}



int main(){
	cin>>n>>m;
	
	for (int i=1; i<= m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	// dem thanh phan lien thong binh thuong
	for (int i=1; i<=n; i++){
		if ( visited[i]== false){
			BFS(i,0,0);
			tplt+=1;
		}
	}
	
	int x,y;
	cin>>x>>y;
	
	// dem thanh phan lien thong bo dinh x va y
	memset(visited, false, sizeof(visited));
	for (int i=1; i<=n; i++){
		if ( visited[i]== false){
			BFS(i,x,y);
			tplt2+=1;
		}
	}
	if (tplt2>tplt){
		cout<<"YES"<<endl;
	}else{
		cout<<"NO"<<endl;
	}
	return 0;
}
'''


# KHỚP:  khi xóa đỉnh đó sẽ làm tăng thành phần liên thông


'''     
#include<bits/stdc++.h>
using namespace std;


int n, m;

int tplt;

int khop;

vector<int> adj[1001];
bool visited[1001];

// BFS binh thuong
void BFS(int u){
    visited[u] = true;

    queue<int> q; q.push(u);

    while(!q.empty()){
        int u = q.front();
        q.pop();
        for(int v : adj[u]){
            if(!visited[v]){
                q.push(v);
                visited[v] = true;
            }
        }
    }

}


int main(){

    cin >> n >> m;

    for(int i = 1; i <= m; i++){
        int x, y; cin >> x >> y;
        adj[x].push_back(y);
        adj[y].push_back(x);
   }
	// dem thanh phan lien thong binh thuong
    for(int i = 1; i <= n; i++){
        if(!visited[i]){
            BFS(i);
            tplt++;
        }
    }
    // dem thanh phan lien thong khi da bo gia tri i
   for(int i = 1; i <= n; i++){
        int cnt = 0;
        memset(visited, false, sizeof(visited));
        visited[i] = true;
    // sau khi da cho i= true( loai i) thi kiem tra nhu bth o tren
        for(int j = 1; j <= n; j++){
            if(!visited[j]){
                cnt++;
                BFS(j);
            }
        }

        if(cnt > tplt){
            cout << i << " ";
            khop++;
        }
   }

   cout << "\n";

   cout << khop << "\n";



}
'''

# Đồ thị 2D
# đường đi bình thường -> DFS
# đường đi ngắn nhất -> BFS
'''
#include <bits/stdc++.h>
using namespace std;

// thuat toan loang
bool visited[1001][1001];

int n, m;

char a[1001][1001]; // chua 0 va 1, danh dau theo de co duoc di khong

int dis[1001][1001]; // luu khoang cach tu (i,j) -> (s,t)

int i, j; 
int s, t;

// quan ma co 8 cach di
int dx[8] = {-2, -2, -1, -1, 2, 2, 1, 1};
int dy[8] = {-1, 1, 2, -2, 1, -1, -2, 2};

// phan dfs
void DFS(int i, int j) {
    visited[i][j] = true;
    // tai vi trí (i,j) tìm xem có duong di nào di duoc ko
    for (int k = 0; k < 8; k++) {
        int i1 = i + dx[k];
        int j1 = j + dy[k];
        // i1,j1 van nam trong ban co, ="1"-> có the di chuyen dc, visited= false-> chua dc tham
        if (i1 <= n && j1 <= m && i1 >= 0 && j1 >= 0 && a[i1][j1] == '1' && !visited[i1][j1]) {
            if (i1 == s && j1 == t) { // neu da de dich(s,t) -< return
                dis[i1][j1] = dis[i][j] + 1; // kc+=1
                return;
            } else {
                dis[i1][j1] = dis[i][j] + 1; // chon di toi (i1,j1)

                DFS(i1, j1); // di tiep tu (i1,j1)->....
            }
        }
    }
}

// phan BFS tuong tu
void BFS(int i, int j) {
    visited[i][j] = true;
    queue<pair<int, int>> q;
    q.push({i, j});
    dis[i][j] = 0;

    while (!q.empty()) {
        pair<int, int> top = q.front();
        q.pop();

        for (int k = 0; k < 8; k++) {
            int i1 = top.first + dx[k];
            int j1 = top.second + dy[k];

            if (i1 <= n && j1 <= m && i1 >= 0 && j1 >= 0 && a[i1][j1] == '1' && !visited[i1][j1]) {
                if (i1 == s && j1 == t) {
                    dis[i1][j1] = dis[top.first][top.second] + 1;
                    return;
                } else {
                    visited[i1][j1] = true;
                    dis[i1][j1] = dis[top.first][top.second] + 1;
                    q.push({i1, j1});
                }
            }
        }
    }
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> a[i][j];
        }
    }

    cin >> i >> j >> s >> t;

   
    i--; j--; s--; t--;

    
    memset(dis, -1, sizeof(dis));
    memset(visited, false, sizeof(visited));

    // DFS(i, j);

    BFS(i, j);

    if (!visited[s][t]) {
        cout << -1 << "\n";
    } else {
        cout << dis[s][t] << "\n";
    }

    return 0;
}
'''


# Chu trình ( Có hướng)
'''  
#  include <bits/stdc++.h>
using namespace std;

vector<int> adj[1001];
int color[1001];
int n,m;


bool DFS( int u){
	color[u]=1;
	
	for ( int v:adj[u]){
		if ( color[v]==0){
			if (DFS(v)){
				return true;
			}
			
		}else if ( color[v]=1) {
			return true;
		}
	}
	
	color[u]=2;
	return false;
	
}


int main(){
	cin>> n>>m;
	for ( int i=1; i<= m;i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
	}
	
	memset(color,0, sizeof(color));
	
	for ( int i=1; i<= n; i++){
		
		if ( color[i]==0){
			if ( DFS(i)){
				cout<<"OK"<<endl;
				return 0;
			}
		}
	}
	cout<< "NO"<<endl;
}



'''



#  
# TÌM TỔNG W NHỎ NHẤT SAO CHO ĐI QUA TẤT CẢ CÁC ĐIỂM ( CÂY KHUNG)
'''    
# include <bits/stdc++.h>
using namespace std;


int n,m;

int d;

vector< pair<int, int> > adj[1001];
bool taken[1001];

void Prim(int s){
	taken[s]= true;
	priority_queue<pair< int, int> , vector< pair<int,int> > , greater< pair<int, int> > > qp;


	// them s vao
	for ( auto x: adj[s]){
		if (!taken[x.first]){  
			qp.push( {x.second, x.first});  
		}
	}
 
 
	while ( !qp.empty()){
		pair<int, int> top= qp.top();
		qp.pop();
		
		int u= top.second;
		int w= top.first;
		
		if ( !taken[u]){
			d+=w;
			// them u vao
			taken[u]= true;
			for ( auto x: adj[u]){
				if (!taken[x.first]){
					qp.push({ x.second, x.first});
				}
			}
		}
		
	}
	cout<< d<< endl;
}

int main(){
	
	cin>> n>>m;
	
	 for(int i = 1; i <= m; i++){
        int x,y,w;
        cin >> x >> y >> w;
        adj[x].push_back({y, w});
        adj[y].push_back({x, w});
    }

    Prim(1);

}
'''





# SẮP XẾP TOPO------> s.push(u);  //cho full dinh u vao sau khi tham 

'''
#include<bits/stdc++.h>

using namespace std;

int n, m;
vector<int> adj[1001];
bool visited[1001];

stack<int> s;  

void DFS(int u){
    visited[u] = true;
    for(auto x: adj[u]){
        if(!visited[x]){
            DFS(x);
        }
    }

    s.push(u);  //cho full dinh u vao sau khi tham 

}

int main(){
    cin >> n >> m;
    for(int i = 1; i <= m; i++){
        int x,y; cin >> x >> y;
        adj[x].push_back(y);
    }

    for(int i = 1; i <= n; i++){
        if(!visited[i]){
            DFS(i);
        }
    }

    while(!s.empty()){
        cout << s.top() << "\n";
        s.pop();
    }


}
'''

# DIJKSTRA : TÌM ĐƯỜNG ĐI NGẮN NHẤT TỪ 1 ĐỈNH ĐẾN 1 ĐỈNH


# đường đi ngắn nhất từ s-> t, có truy vết lun
'''    
# include <bits/stdc++.h>
using namespace std;

int n,m;

vector<pair<int,int>> adj[1001];

void dj(int s, int t){
    
	vector<int> dist( n+1, 1e9); 
	vector<int> par(n+1, -1);
 
	priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> q;
	
	dist[s]=0;
	q.push({0, s});	
	
	while ( !q.empty()){
		
		pair<int,int>top= q.top();
		q.pop();
		
		if (top.first> dist[top.second]){
			continue;
		}
		
		for ( auto x: adj[top.second]){
			int v= x.first;
			int w= x.second;
			
			if ( dist[top.second]+ w < dist[v]){
       
				dist[v]= dist[top.second]+w;
				par[v]= top.second;  
				q.push({dist[v], v});
				
				
			}
		}
		
	}
	
	
	
	if ( dist[t] == 1e9){
		cout<< " khong co dg di tu s-> t"<<endl;
	}else{
		cout<< dist[t];
	}
//	

//	vector<int> truy;

//	for ( int i=t; i!=-1; i= par[i]){
//		truy.push_back(i);
//	}
//	
//	reverse( truy.begin(), truy.end());
//	for ( auto x: truy){
//		cout<<x<<" ";
//	}
	
	
}

int main(){
	
	cin>> n>>m;
	
	for ( int i=1; i<= m; i++){
		int x, y,w;
		cin>> x>>y>>w;
		adj[x].push_back({y,w});
		adj[y].push_back({x,w});
	}
	
	int s,t;
	cin>> s>>t;
	dj(s,t);
	
}
'''


# THÀNH PHẦN LIÊN THÔNG MẠNH

#  Thuật Toán Kosaraju 
# CÓ HƯỚNG
'''   
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<int> adj[1001];  
vector<int> t_adj[1001];  
stack<int> st;
bool visited[1001]; 

void DFS1(int u) {
    visited[u] = true;
    for (int v : adj[u]) {
        if (!visited[v]) {
            DFS1(v);  
        }
    }
    st.push(u);  
}

void DFS2(int u) {
    visited[u] = true;
    cout << u << ' ';
    for (int v : t_adj[u]) {
        if (!visited[v]) { 
            DFS2(v);  
        }
    }
}

void K() {
    for (int i = 1; i <= n; i++) {
        if (!visited[i]) {
            DFS1(i);
        }
    }

    memset(visited, false, sizeof(visited));  // đặt lại full mảng = false

    int cnt = 0;

    while (!st.empty()) {
        int top = st.top();
        st.pop();

        if (!visited[top]) {  
            cnt++;  
            DFS2(top);  
            cout << endl;
        }
    }
}

int main() {
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int x, y;
        cin >> x >> y;
        adj[x].push_back(y);
        t_adj[y].push_back(x);
    }
    K();
    return 0;
}


'''







################################################################################

'''
ios_base::sync_with_stdio(false);
cin.tie(NULL);
cout.tie(NULL);
'''

'''
freopen("findk1.inp", "r" , stdin);
freopen("findk1.out", "w", stdout);
'''





'''getline( cin, s);''''  -----> nhập xâu trên 1 dòng'''