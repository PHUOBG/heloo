############################################ XỬ LÝ XÂU

# kiểm tra xâu đối xứng:  s[i] != s[s.size()-i-1]


# Tìm xâu đối xứng dài nhất

'''
i-> i   -----> f[i][i]=true
i-> i+1 ------> f[i][i+1]= true

for ( int k=2; k<n; k++){   // khoang cach tu ( i-> j)
	for ( int i=0; i< n-k; i++){
		int j= i+k;
		f[i][j]= f[i+1][ j-1] && ( s[i]== s[j]);  // true && true
	}
}

if ( f[i][j]){  // tra ve true
	res= max( res, j-i+1);
}
'''

# số từ cần thêm để thành xâu đối xứng


'''
i-> i   -----> f[i][i]=0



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

------> f[0][ n-1]
'''

# chuyển số sang xâu

#int num = stoi(str);
#stoi-> " "


# kiểm tra số, xâu không

# isdigit(s) -> số
# isalpha(s) -> chữ

# python....   isdigit()






################################################## THAM LAM



################################################### SỐ HỌC

# Nền cơ bản phân tích thừa số nguyên tố
'''
for ( int i=2; i<=  sqrt( n);  i++){
		while ( n%i==0){
			n/=i;
			cout<< i<<endl;
			
		}
	}
	if ( n>1){
		cout<< n;
	}
 '''
 
 
 
# số nguyên tố cùng nhau:  
#  N = 60 = 2^2 * 3^1 * 5^1 
# => Φ(60) = 60 * (1 - 1/2) * (1 - 1/3) * (1 - 1/5) = 16



# Tổng của cấp số cộng: n/2 *(2*u1+(n-1)*d) hoặc n/2 *(u1+un)
# Tổng của cấp số nhân: u1*(q^n-1) / q-1



# GCD

'''int gcd( int a, int b){
	while ( b!=0){
		int temp=b;
		b= a%b;
		a= temp;
	}
	return a;
}
'''


# Dấu hiệu chia hết: (Nội dung bổ sung):
# 	Dấu hiệu chia hết cho 2: Chữ số tận cùng là các số chẵn: { 0; 2; 4; 6; 8 }.
# 	Dấu hiệu chia hết cho 3: Tổng các chữ số chia hết cho 3.
# 	Dấu hiệu chia hết cho 5: Chữ số tận cùng là 0 hoặc 5.




# công thức legend
# + N chia kết cho p^k -> tìm k lớn nhất 
# Ví dụ N = 35 và p = 3 
# thì bậc của 3 trong 35! = 35 / 3 + 35 / 9 + 35 / 27 = 11 + 3 + 1 = 15



# ƯỚC

# đếm số lượng ước

# ví dụ 12= 2^2*3
# (2+1)*(1+1) = 6

'''
for ( int i=1 ; i*i<= 1000001; i++){

		for ( int j= i; i*j<= 1000001; j++){
			
			if ( i==j){
				f[i*j]+=1;
			}else{
				f[i*j]  +=2;
			}
			
		}
	}
'''
# tính tổng

# 12 = 2^2. 3
#->  ((2^3-1)/ 2-1) *  ( (3^2-1/ (3-1))) =28

'''for ( int i=2; i<= sqrt( 1000001);  i++){
		for ( int j= i*i; j<= 1000001; j+=i){
			C[j]+=i;
			if ( i*i  != j){
				C[j]+= j/i;
			}
		}
	}
 
 
'''



# THỪA SỐ NGUYÊN TỐ


'''for (int i=2; i<=1001; i++){
		if (f[i]==0)
			for ( int j=1; i*j<=1001; j++){
				f[i*j]+=i;
			}
		
	}
 '''
 
# MOD cho số âm  ( a %k +k  )

 


# SÀNG NGUYÊN TỐ

'''vector<int> prime( 1001, 1);
	
	
	prime[1]=0;
	
	for ( int i=2; i*i<= 1001; i++){
		if ( prime[i]==1){
			for ( int j= i*i; j<= 1001; j+=i){
				prime[j]=0;
			}
		}
	}
 '''
 

############################################### QUAY LUI


# hoán vị

'''# include <bits/stdc++.h>
using namespace std;

int n;
int a[100001];


bool kiemtra(int i, int k){
	for ( int j=0; j<k; j++){
		if ( a[j]== i){
			return false;
		}
	}
	return true;
}

void hoanvi( int k){
	
	if ( k==n){
		for ( int i=0; i< n; i++){
			cout<< a[i]<<" ";
		}
		cout<< endl;

	}else{
		for ( int i=0; i< n; i++){
			if ( kiemtra( i,k)){
				
				a[k]=i;
				hoanvi(k+1);
			}
		}
		
	}
}

int main(){
	
	cin>> n;
	hoanvi(0);
}

'''

# tổ hợp chập


'''#include <bits/stdc++.h>
using namespace std;

int n, k;
int a[100001];
vector<vector<int>> ketqua; 
vector<int> b; 

void tohop(int l, int k) {
    if (k == 0) {
        ketqua.push_back(b);
        return;
    } else {
        for (int i = l; i < n; i++) {
            b.push_back(a[i]); 
            tohop(i + 1, k - 1); 
            b.pop_back(); 
        }
    }
}

int main() {
    cin >> n;
    
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    
    cin >> k;
    
    tohop(0, k); 
    
    for (const auto& comb : ketqua) {
        for (int val : comb) {
            cout << val << " ";
        }
        cout << endl;
    }
    
    return 0;
}


'''
# const auto&   -> chạy trong vector....abs



'''# include <bits/stdc++.h>
using namespace std;



int n;
string a[2]= {"b", "w"};

string temp[10001];

int dem=0;
void sinh( int k){
	
	if ( k==n){
		dem+=1;
		for ( auto x: temp){
			cout<< x<<"";
		}
		
		cout<< endl;
	}else{
		for ( int i=0; i< 2;i++ ){
			temp[k]= a[i];
			sinh( k+1);
		}
	}
}

int main(){
	
	cin>> n;
	sinh(0);
	cout<< dem<<endl;
	
}
'''




# Công thức ficbonaci    f[i]= f[i-1] + f[i-2]



# n = 2 kết quả phải đưa ra 4 xâu sau: "00", "01", "10", "11"
'''# include <bits/stdc++.h>
using namespace std;

int n=2;
int a[1000];
void kaka(int k){
	if (k==n){
		for(int i=1; i<=n; i++){
			cout<<a[i];
		}
		cout<<endl;
	}else{
		for (int i=0;i<2; i++){
			a[k]=i;
			kaka(k+1);
		}
	}
	
}

int main(){
	kaka(0);
	return 0;
	
}'''




# QUY HOẠCH ĐỘNG



# Xâu con chung
'''for ( int i=1; i<= n; i++){
		for ( int j=1; j<= n; j++){
			if ( a[i]== b[i]) {
				f[i][j]= f[i-1][j-1]+1;
			}else{
				f[i][j]= max( f[i-1][j], f[i][j-1]);
			}
		}
	}
 '''
 
 
# Dãy con tăng dài nhất
'''
for ( int i=1; i<= n; i++){
		f[i]=0;
		for ( int j=0; j< i; j++){
			if ( a[j]< a[i]){
				f[i]= max( f[i], f[j]+1);
			}
		}
		res= max( res, f[i]);
	}
'''




# PREFIXSUM

# 2D
# Cho t truy vấn có dạng x y p q, với mỗi truy
# vấn, in ra tổng các số trong bảng chữ nhật con có hai góc đối diện là ô (x, y) và
# ô (p, q).

'''
F[i][j]= F[i-1][j]+ F[i][j-1] - F[i-1][j-1]+ a[i][j];
cout<< F[p][q]- F[x-1][q]- F[p][y-1]+ F[x-1][y-1]<<endl;
'''



# Tìm kím nhị phân số thực
# 1E-10  -> 0
# mid = (l + r) / 2.0;
# int -> double





######################### IN RA L ######################



	# 	if (check( mid) >= n){
	# 		r= mid-1;
	# 	}else{
	# 		l= mid+1;
	# 	}
	# }
	
	# return l;
 
 
 
 
# BNS
 
''' include <bits/stdc++.h>
using namespace std;


int n;

int a[1001];
int f[1001];


int main(){
	
	cin>> n;
	
	for ( int i=1; i<= n; i++){
		cin>> a[i];
		f[i]= f[i-1]+ a[i];
		
	}
	
	int ma= -1e8;
	int mi= 1e8;
	for ( int i=0; i<= n; i++){
		
		ma = max( { ma, a[i], f[i]- mi   });
		mi = min( f[i], mi  );
	}
	cout<< ma<<endl;
	
}

''' 
 
 
# Tìm kiếm nhị phân trên mảng số thực 
# 1E-10  -> 
# double




# nhập cả khoảng trắng  getline(cin, s);



'''
   vector< set<int>  > prime(1000001);
 	for (int i = 2; i <= 1000000; i++) {
        if (prime[i].empty()) {
            for (int j = i; j <= 1000000; j += i) {
                prime[j].insert(i);
            }
        }
    }
   
   
   '''
   
   
   
   
   
   
   
   
   
   
   
   
   
   
# NHỚ THÊM TÝ SEGMENT TREE
'''#include <bits/stdc++.h>
using namespace std;

#define int long long

int tree[4 * 100001];
int a[100001];
int n, q;

void build(int id, int l, int r) {
    if (l == r) {
        tree[id] = a[l];  
        return;
    }

    int mid = (l + r) / 2;

    build(id * 2, l, mid);         
    build(id * 2 + 1, mid + 1, r); 

    tree[id] = max(tree[id * 2], tree[id * 2 + 1]); 
}

int get(int id, int l, int r, int u, int v) {
    if (u > r || v < l) {
        return -1; 
    }

    if (u <= l && r <= v) {
        return tree[id]; 
    }

    int mid = (l + r) / 2;

    int t1 = get(id * 2, l, mid, u, v);         
    int t2 = get(id * 2 + 1, mid + 1, r, u, v); 

    return max(t1, t2); 
}

signed main() {
    cin >> n >> q;

    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    build(1, 1, n); 

    for (int i = 1; i <= q; i++) {
        int a, b;
        cin >> a >> b;

        int ma = get(1, 1, n, a, b); 
        cout << ma << endl; 
    }

    return 0;
}
'''


# CODE BAN SƠ


'''  
#include<bits/stdc++.h>
using namespace std;
#define int long long

int tree[4*100001];

int n, q; int a[100001];
// nút id nó sẽ quản lý 2 nút id*2, id*2 + 1
void build(int id, int l, int r){

    if(l == r){
        tree[id] = a[l];
        return;
    }

    int mid = (l + r)/2;

    build(id*2, l, mid);
    build(id*2 + 1, mid + 1, r);

    tree[id] = tree[id*2] + tree[id*2 + 1];
}

void update(int id, int l, int r, int x, int val){
    if(l > x || r < x) return;

    if(l == r && l == x){
        tree[id] = val;
        a[x] = val;
        return;
    }

    int m = (l + r)/2;

    update(id*2, l , m, x, val);
    update(id*2 + 1, m + 1, r, x, val);

    tree[id] = tree[id*2] + tree[id*2 + 1];
}

int get(int id, int l, int r, int u, int v){
    if(u > r || v < l){
        return 0;
    }

    if(u <= l && r <= v){
        return tree[id]; 
    }

    int mid = (l + r)/2;

    int t1 = get(id*2, l, mid, u, v);
    int t2 = get(id*2 + 1, mid + 1, r, u, v);

    return t1 + t2;
}


signed main(){
    // Tree là dạng đồ thị đặc biệt, giữa 2 đỉnh chỉ có 1 đường nối và ko có chu trình
    // Segment tree ( IT - interval tree ) là cây nhị phân mỗi đỉnh cha chứa 2 đỉnh con
    cin >> n >> q;

    build(1, 1, n);

    while(q--){
        int k; cin >> k;
        if(k == 1){
            int x,y; cin >> x >> y;
            update(1, 1, n, x, y);
        }
        else if(k == 2){
            int l, r; cin >> l >> r;
            cout << get(1,1,n,l,r) << "\n";
        }
    }
    


}'''