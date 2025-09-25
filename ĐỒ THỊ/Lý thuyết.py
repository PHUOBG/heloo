############################################################## ĐỒ THỊ 1 #####################################################

# lÝ THUYẾT

# G = <V, E> có 4 loại (đơn, đa) - ( có hướng, vô hướng )
# đỉnh u, v gọi là 2 đỉnh kề nhau nếu tồn tại 1 cạnh nối liền giữa hai đỉnh
# Cạnh liên thuộc là cạnh nối giữa 2 đỉnh kề nhau

# Đơn đồ thị vô hướng bậc của đỉnh = số cạnh nối vs nó

# Đơn đồ thị có hướng có bán bậc ra, bán bậc vào : kí hiệu lần lượt là deg+(u), deg-(u)
# Tổng bán bậc vào của mọi đỉnh = tổng bán bậc ra của mọi đỉnh

# Chu trình là 1 vòng ( đường đi mà quay lại điểm xuất phát )
# Chu trình đơn thì ko có 2 đỉnh nào bị lặp

# Liên thông và TPLT

# Liên thông mạnh là bốc bừa 2 đỉnh luôn có đường đi ( có hướng )
# Liên thông yếu là 1 đồ thị có hướng khi bỏ các hướng đi nó sẽ thành 1 đồ thị liên thông vô hướng




####################################### Các Cách Biểu Diễn Đồ Thị ################################################



# Ma Trận Kề ( có dạng mảng 2 chiều)
'''
# include <bits/stdc++.h>
using namespace std;

int adj[10001][10001];

int main(){
	int n,m;
	cin>>n>>m;
	
	for (int i=1; i<= m; i++)
	{
		int u,v;
		cin>>u>>v;
		adj[u][v]++;
		adj[v][u]++;  // vô hướng thì thêm dòng này
	}
	for ( int i=1; i<=m; i++){
		for (int j=1; j<= n;j++){
			cout<<adj[i][j]<<endl;
		}
	}
}
'''
# Danh Sách Cạnh ( dạng vector)
'''
# include <bits/stdc++.h>
using namespace std;

vector< pair<int,int>   > a;

int main(){
	int n,m;
	cin>>n>>m;
	
	for (int i=1; i<= m; i++)
	{
		int u,v;
		cin>>u>>v;
		a.push_back(make_pair(u,v));  
	}
	for ( int i=0; i<m; i++){
		cout << "(" << a[i].first << ", " << a[i].second << ")\n";
	}
}
'''
# Danh Sách kề 
'''
#include <bits/stdc++.h>
using namespace std;

vector<int> a[1001];

int main() {
    int n, m;
    cin >> n >> m;
    
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        a[u].push_back(v);
        a[v].push_back(u);  // vô hướng thì thêm dòng này
    }
    
    for (int i = 1; i <= n; i++) {
        cout<<i<<':';
    	for (int j: a[i] ){
    		cout<<' '<<j;
		}
		cout<<endl;
    }
    
    return 0;
}
'''

# Giải thuật tìm kiếm theo chiều sâu DFS

'''
# include <bits/stdc++.h>
using namespace std;

vector< int> adj[1001];
bool visited[1001];
int n,m, cnt;

void DFS(int u){
	visited[u]= true;
	
	for ( int v: adj[u]){
		if (visited[v]== false){
			DFS(v);
		}
	}
}

int main(){
	cin>>n>>m;
	// bieu dien ma tran bang danh sach ke
	
	for (int i=1; i<=m; i++){
		int x,y;
		cin>>x>>y;
		
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1; i<= n; i++){
		if (visited[i]== false){
			DFS(i);
			cnt+=1;  // so thanh phan lien thong
		}
	}
}
'''




# bài tập DFS:
# Cho một cây gồm n đỉnh (1\leq n < 10^{5}). Hãy in ra các đỉnh được xét lần lượt trong quá trình DFS. Coi đỉnh 1 là gốc.
# Input:
# Dòng 1: Gồm số nguyên n thể hiện cho số đỉnh của cây (1\leq n < 10^{5}).
# n-1 dòng tiếp theo: Gồm hai số nguyên u, v (1\leq u,v\leq n, u\neq v) thể hiện một cạnh giữa u và v trên cây
# Output:
# Dòng 1: Một dòng thể hiện các đỉnh được đi qua theo thứ tự trong quá trình DFS
# Ví dụ:
# Input	Output
# 8 7
# 1 2
# 2 3
# 3 4
# 2 5
# 1 6
# 6 7
# 3 8

'''   
# include <bits/stdc++.h>
using namespace std;

vector< int> adj[1001];
bool visited[1001];
int n,m, cnt;

void DFS(int u){
	visited[u]= true;
	cout<<u;
	for ( int v: adj[u]){
		if (visited[v]== false){
			DFS(v);
		}
	}
}

int main(){
	cin>>n>>m;
	// bieu dien ma tran bang danh sach ke
	
	for (int i=1; i<=m; i++){
		int x,y;
		cin>>x>>y;
		
		adj[x].push_back(y);
		adj[y].push_back(x);
	}
	
	for (int i=1; i<= n; i++){
		if (visited[i]== false){
			DFS(i);
			
			cnt+=1;  // so thanh phan lien thong
		}
	}
}
'''
# Giải thuật tìm kiếm theo chiều ngang BFS
'''   
# include <bits/stdc++.h>
using namespace std;

vector <int> adj[1001];
bool visited[1001];
int n,m,cnt;
// cnt : dem thanh phan lien thong

void BFS(int u){
	queue<int> q;
	visited[u]= true;
	
	q.push(u);
	while (!q.empty()){ // neu hang doi rong
		int u= q.front();
		q.pop();
		for (int v: adj[u]){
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
	
	for (int i=1; i<=n; i++){
		if (visited[i]==false){
			BFS(i);
			cnt++;
		}
	}
}
'''







# bài tập
# Cho một cây gồm n đỉnh (1\leq n < 10^{5}). Hãy in ra các đỉnh được xét lần lượt trong quá trình BFS. Coi đỉnh 1 là gốc.
# Input:
# Dòng 1: Gồm số nguyên n thể hiện cho số đỉnh của cây (1\leq n < 10^{5}).
# n-1 dòng tiếp theo: Gồm hai số nguyên u, v (1\leq u,v\leq n, u\neq v) thể hiện một cạnh giữa u và v trên cây
# Output:
# Dòng 1: Một dòng thể hiện các đỉnh được đi qua theo thứ tự trong quá trình BFS
# Ví dụ:
# Input	Output
# 8
# 1 2
# 2 3
# 3 4
# 2 5
# 1 6
# 6 7
# 3 8
# 1 2 6 3 5 7 4 8

''' 
# include <bits/stdc++.h>
using namespace std;

vector <int> adj[1001];
bool visited[1001];
int n,m,cnt;
// cnt : dem thanh phan lien thong

void BFS(int u){
	queue<int> q;
	visited[u]= true;
	cout<<u<<' ';
	q.push(u);
	while (!q.empty()){ // neu hang doi rong
		int u= q.front();
		q.pop();
		for (int v: adj[u]){
			if (visited[v]== false){
				q.push(v);
				visited[v]= true;
				cout<<v<<' ';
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
	
	for (int i=1; i<=n; i++){
		if (visited[i]==false){
			BFS(i);
			cnt++;
		}
	}
}
'''


# Đếm thành phân liên thông = cnt
'''
....................
for (int i=1; i<=n; i++){
		if (visited[i]==false){
			BFS(i);
			cnt++;     // với mỗi đỉnh chưa được thăm= 1 thành phần liên thông mới
		}
	}
........................
'''
# In đường đi từ đỉnh v về lại đỉnh u
'''
# include <bits/stdc++.h>
using namespace std;

vector <int> adj[1001];
bool visited[1001];
int n,m,cnt;
// cnt : dem thanh phan lien thong

// in ra duong di tu dinh v ve dinh u
int f[1001];

void BFS(int u){
	queue<int> q;
	visited[u]= true;
	//cout<<u<<' ';
	q.push(u);
	while (!q.empty()){ // neu hang doi rong
		int u= q.front();
		q.pop();
		for (int v: adj[u]){
			if (visited[v]== false){
				q.push(v);
				visited[v]= true;
				f[v]=u;
				//cout<<v<<' ';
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
	
	for (int i=1; i<=n; i++){
		if (visited[i]==false){
			BFS(i);
			cnt++;
		}
	}
	
	
	int u,v;
	cin>>u>>v;
	while (u!=v){
		cout<<v<<' ';
		v=f[v];
	}
	cout<<u;
}
'''









################################################################ ĐỒ THỊ 2 #############################################################################
######### CHÚ Ý CHỈ SỬ DỤNG CHO ĐỒ THỊ VÔ HƯỚNG #####################

# CẦU  - Khi xóa  đường đó thì số thành phần liên thông tăng lên
# Kiểm tra xem cặp (x,y)- đường nối giữa x và y 
# có phải là CẦU của đồ thị không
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


# KHỚP - khi xóa đỉnh đó sẽ làm tăng thành phần liên thông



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

# ĐỒ THỊ 2D

# tìm đường đi của một quân mã trên bàn cờ từ vị trí ban đầu (i, j) đến vị trí đích (s, t) với các bước di chuyển hợp lệ của quân mã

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


# Chu Trình:   1 điểm đi 1 vòng về lại điểm đó
'''
# include <bits/stdc++.h>
using namespace std;
vector<int> adj[1001];
int color[1001];
int n,m;

bool DFS(int u){
	color[u]= 1;
	for (int v: adj[u]){
		if (color[v]==0){
			if (DFS(v)){
				return true;
			}
		}else if ( color[v]==1){
			return true;
		}
	}
	color[u]= 2;
	return false;
}
int main(){
	cin>>n>>m;
	for (int i=1; i<=m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].push_back(y);
	}
	memset(color, 0, sizeof(color)); 
	for (int i=1; i<= n; i++){
		if(color[i]==0){
			if (DFS(i)){
				cout<<"OK"<<endl;
				return 0;
			}
		}
	}
	cout<<"NO"<<endl;
}'''


###################################################################### ĐỒ THỊ 3 ######################################################################

######### Cây khung  ###### tìm tổng nhỏ nhất w các cạnh sao cho đi qua tất cả các điểm( ko cần theo thứ tự)
# / Bài toán cây khung ( spanning tree )


# TÌM RA ĐƯỜNG ĐI CÓ TRỌNG LƯỢNG NHỎ NHẤT CÓ THỂ ( ĐI FULL ĐỈNH CỦA ĐỒ THỊ LUN)




# // Cây khung là 1 dạng đồ thị đặc biệt , có cạnh nối giữa tất cả các đỉnh và không có chu trình
# // 1 đồ thị liên thông luôn có ít nhất 1 cây khung


# // Cây khung cực tiểu (Prim, Kruskal - thuật toán tham lam)



# // Gộp và kiểm tra

# // Sử dụng DSU ( union - find )
# UNION FIND

'''
# include <bits/stdc++.h>
using namespace std;

int n;
int parent[1001];
int siz[1001];
// Find parent
int Find( int u){
	if (u== parent[u]){
		return u;
	}else{
		parent[u]= Find(parent[u]);
	}
}

// gộp
bool Union(int u, int v){
	
	int x= Find(u);
	int y= Find(v);
	
	if (x==y){
		return false;
	}
	if (siz[x]>= siz[y]){
		siz[x]+= siz[y];
		parent[y]=x;
	}else if( siz[x]< siz[y]){
		siz[y]+= siz[x];
		parent[x]=y;
	}
	
	return true;
}

// make_set
int main(){
	cin>>n;
	for (int i=1; i<= n; i++){
		parent[i]=1;
		siz[i]=1;
	}
}
'''



# Kruskal - tìm cây khung nhỏ nhất
# chọn lần lượt các cạnh nhỏ nhất ở cách đỉnh bất kỳ sao cho không tạo thành chu trình

'''
#include <bits/stdc++.h>
using namespace std;

// O(V + E) - độ phức tạp không gian
int n, m;
int parent[1001];
int siz[1001];

// Kruskal
int d = 0; // Khởi tạo biến d để lưu tổng trọng số
struct edge {
    int x, y, w;
};

vector<edge> e; // Khởi tạo vector để lưu các cạnh

// Hàm Find với path compression
int Find(int u) {
    if (u == parent[u]) {
        return u;
    } else {
        return parent[u] = Find(parent[u]);
    }
}

// Hàm Union với union by size
bool Union(int u, int v) {
    int x = Find(u);
    int y = Find(v);

    if (x == y) return false;

    if (siz[x] >= siz[y]) {
        siz[x] += siz[y];
        parent[y] = x;
    } else {
        siz[y] += siz[x];
        parent[x] = y;
    }

    return true;
}

void Kruskal() {
    // Sắp xếp các cạnh theo trọng số tăng dần
    vector<edge> save;
    sort(e.begin(), e.end(), [](edge x, edge y) -> bool {
        return x.w < y.w;
    });

    for (auto k : e) {
        if (save.size() == n - 1) break;    // Nếu đã đủ n-1 cạnh

        if (Union(k.x, k.y)) {  // Nếu thêm cạnh k vào thì không tạo chu trình
            save.push_back(k);
            d += k.w;
        }
    }

    cout << d << "\n";
    for (auto E : save) {
        cout << E.x << " " << E.y << " " << E.w << "\n";
    }
}

int main() {
    cin >> n >> m;
    e.resize(m); // Khởi tạo kích thước cho vector e

    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        siz[i] = 1;
    }

    for (int i = 0; i < m; i++) {
        cin >> e[i].x >> e[i].y >> e[i].w;
    }

    Kruskal();

    return 0;
}

'''


# PRIM

# chọn lần lượt các cạnh nhỏ nhất, rồi chọn tiếp các cạnh nhỏ nhất trong các
# cạnh nối với các đỉnh đã có trong cây khung



'''#include<bits/stdc++.h>
using namespace std;

int n, m;

int d;

vector<pair<int, int>> adj[1001];
bool taken[1001];

void Prim(int s){
   priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int,int>>> pq;
    taken[s] = true;  // đánh dấu đỉnh s đã thêm vào cây khung
    
    
    // cho các cạnh kề của đỉnh s vào  pq
    for(auto x : adj[s]){
        if(!taken[x.first]){
            pq.push({x.second, x.first});
        }
    }
    //  lấy các cạnh có w nhỏ nhất từ pq thêm vào cây khung 
    while(!pq.empty()){
        pair<int, int> top = pq.top();  
        pq.pop();
        int u = top.second; int w = top.first; 
        if(!taken[u]){ // nếu chưa đc thêm vào cây khung
            taken[u] = true;  // thì thêm vào
            d += w;   // cộng trọng số vào để result
            for(auto x : adj[u]){  // tiếp tục đưa các cạnh kề của u vào pq
                if(!taken[x.first]){
                    pq.push({x.second, x.first});
                }
            }
        }
    }


    cout << d << "\n";

}



int main(){
    cin >> n >> m;

    for(int i = 1; i <= m; i++){
        int x,y,w;
        cin >> x >> y >> w;
        adj[x].push_back({y, w});
        adj[y].push_back({x, w});
    }

    Prim(1);

}
'''


############################################################# ĐỒ THỊ  4 ###########################################################################



# sắp xếp topo-> dùng DFS
# Thứ tự Tô-pô của một đồ thị có hướng là một thứ tự sắp xếp của các đỉnh
# sao cho với mọi cung từ đỉnh  đến đỉnh  trong đồ thị,  luôn nằm trước.

'''  
#include<bits/stdc++.h>

using namespace std;

int n, m;
vector<int> adj[1001];
int visited[1001];

stack<int> s;  // lưu thứ tự topo

void DFS(int u){
    visited[u] = true;
    for(auto x: adj[u]){
        if(!visited[x]){
            DFS(x);
        }
    }

    s.push(u);  // cho u vào s khi đã thăm xong hết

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

# Kahn -> dùng BFS


'''
#include<bits/stdc++.h>

using namespace std;

int n, m;
int degree[1001];
vector<int> adj[1001];


void Kahn(){
    queue<int> q;
    for(int i = 1; i <= n; i++){
        if(degree[i] == 0){
            q.push(i);
        }
    }

    vector<int> topo;
    while(!q.empty()){
        int u = q.front(); q.pop();
        topo.push_back(u);   // đưa u vào hàng đợi topo   
        for(int v : adj[u]){
            degree[v]--;
            if(degree[v] == 0){
                q.push(v);
            }
        }
    }

    if(topo.size() < n) cout << "Co chu trinh" << "\n"; 
    else{
        for(auto x : topo){
            cout << x << " ";
        }
    }

}



int main(){
    cin >> n >> m;
    for(int i = 1; i <= m; i++){
        int x, y; cin >> x >> y;
        adj[x].push_back(y);
        degree[y]++;
    }

    Kahn();
}

'''  


#################################################################### ĐỒ thị 5 #########################################################################

# Thuật toán Dijkstra  tìm đường đi ngắn nhất từ 1 đỉnh đến các đỉnh còn lại trong đồ thị 


'''   
# include <bits/stdc++.h>
using namespace std;

int n,m;
vector< pair<int,int> > adj[1001];


void Dj( int s){
	vector< int> dist(n+1, 1e9);   // lua khoang cach tu dinh nguon den dinh v ( voi dist[v])
	priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> q;
	
	
	dist[s]=0;
	q.push({0,s});
	
	while (!q.empty()){
		 
		pair<int,int> top= q.top();  // lay gia tri nho nhat ra
		
		q.pop();
		// first = w, second = s
		if ( top.first> dist[top.second]){
			continue;
		}
		for ( auto x: adj[top.second]){
			
			// tai vi tri x hien tai, so sanh neu + them dist cua top va dist hien tai cua no
			if ( dist[top.second]+ x.second  <  dist[x.first]){
				dist[x.first]= dist[top.second]+ x.second ;
				q.push({dist[x.first],  x.first });
			}		
		}
	}
	
	for ( int i=1; i<= n; i++){
		cout<< dist[i]<<endl;
	}
}


int main(){
	cin>>n>>m;
	
	for (int i=1; i<= m; i++){
		int x,y,w;
		cin>> x>>y>> w;
		
		adj[x]. push_back({ y,w});
		
	}
	
	Dj(1);
	
}


''' 
# đường đi ngắn nhất từ s-> t, có truy vết lun
'''    
# include <bits/stdc++.h>
using namespace std;

int n,m;

vector<pair<int,int>> adj[1001];

void dj(int s, int t){
	vector<int> dist( n+1, 1e9);  // luu khoang cach tu dinh nguon den cac dinh khac
	vector<int> par(n+1, -1);
	priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> q;
	
	dist[s]=0;
	
	q.push({0, s});	
	
	while ( !q.empty()){
		
		pair<int,int>top= q.top();
		q.pop();
		
		// first = w, second = s
		if (top.first> dist[top.second]){
			continue;
		}
		
		for ( auto x: adj[top.second]){
			int v= x.first;
			int w= x.second;
			
			// tai vi tri x hien tai, so sanh neu + them dist cua top va dist hien tai cua no
			if ( dist[top.second]+ w < dist[v]){
				dist[v]= dist[top.second]+w;
				
				par[v]= top.second;  // cap nhat cha cua v là top.second
				
				q.push({dist[v], v});
				
				
			}
		}
		
	}
	
	
	// in ra khoang cach tu s -> t
	
	if ( dist[t] == 1e9){
		cout<< " khong co dg di tu s-> t"<<endl;
	}else{
		cout<< dist[t];
	}
//	
//	// truy vet duong di
//	vector<int> truy;
//	// truy lan theo par tu t lui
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
#################################################### ĐỒ THỊ 6 ############################################################


# CHU TRÌNH EULER
# là chu trình đi qua tất cả các cạnh ĐÚNG 1 LẦN


# ĐƯỜNG ĐI EULER
# là đường đi mà đi qua tất cả các cạnh ĐÚNG 1 LẦN nhưng méo cần phải là 1 chu trình


# Một số cách gọi khác
#         -> Đồ thị có chu trình Euler => đồ thị Euler
#         -> Đồ thị có đường đi Euler  => đồ thị nửa Euler

# Chú Ý: độ thị có chu trình Euler thì sẽ có đường đi Euler ngược lại thì KHONG

####### đối với đồ thị VÔ HƯỚNG #######

# Chu trình Euler ( các đỉnh phải có bán bậc vào = bán bậc ra)

# Đường đi Euler ( phải tồn tại 1 cặp đỉnh (u,v) thoải mãn 
# deg+(u)- deg-(u))=1  và deg-(v) - deg+(v) = 1  
# -------> bắt đầu tại u ; kết thúc tại v hoặc NGƯỢC LẠI


####### đối với đồ thị VÔ HƯỚNG #######

# Chu trình Euler ( các đỉnh phải có bán bậc vào = bán bậc ra)

# Đường đi Euler phải tồn tại 1 cặp đỉnh (u,v) thoải mãn 
# deg+(u)- deg-(u))=1  và deg-(v) - deg+(v) = 1  
# -------> bắt đầu tại u ; kết thúc tại v  KHÔNG NGƯỢC LẠI





# code mẫu CÓ HƯỚNG


'''

# include <bits/stdc++.h>
using namespace std;

set<int> adj[1001];
int deg[1001];
int n,m;


void Euler( int u){
	
	stack<int> s;
	vector<int> tmp;
	s.push(u);
	
	while (!s.empty()){
		
		int x= s.top();
		
		if ( adj[x].size() != 0){
			int y= * adj[x].begin();
			s.push(y);
			adj[x].erase(y);
			adj[y].erase(x);
		}else{
			tmp.push_back(x);
			s.pop();
		}
	}
	reverse(tmp.begin(), tmp.end());
	for ( int x: tmp){
		cout<< x<< ' ';
	}
	
}

int main(){
	cin>>n>>m;
	
	for ( int i=1; i<= m; i++){
		int x,y;
		cin>>x>>y;
		adj[x].insert(y);
		adj[y].insert(x);
		deg[x]++;
		deg[y]++;
	}
	
	// kiem tra chu trinh Euler
	for ( int i=1; i<= n; i++){
		
		if (deg[i]%2!=0){  // ban bac vao phai = ban bac ra
			cout<<-1<<endl;
			return 0;
		}
	}
	
	Euler(1);  // chu trinh euler
	
	
	// kiem tra duong di Euler
	
	int cnt=0;
	int u=1e8;
	for ( int i=1; i<= n; i++){
		if (deg[i]% 2!=0){
			cnt++;  // phai co 2 dinh co deg le 
			u= min(u,i);
		}
	}
	if ( cnt==2 || cnt==0){
		Euler(2);
	}else{
		cout<<" ko"<<endl;
	}
	
}
'''



# code mẫu VÔ HƯỚNG


'''  
#include<bits/stdc++.h>
using namespace std;

set<int> adj[1001];
int in[1001], out[1001];

int n,m;


void Euler(int u){
    stack<int> s;
    vector<int> tmp;

    s.push(u);

    while(!s.empty()){
        int x = s.top();

        if(adj[x].size() != 0){
            int y = *adj[x].begin();
            s.push(y);

            adj[x].erase(y);
        }
        else{
            s.pop();
            tmp.push_back(x);
        }    
    }

    reverse(tmp.begin() , tmp.end());

    for(int x : tmp){
        cout << x << " ";
    }
}


int main(){

    cin >> n >> m;
    while(m--){
        int x,y; cin >> x >> y;
        adj[x].insert(y);
        out[x]++; in[y]++;
    }
    //Kiểm tra chu trình Euler
    // int cnt = 0;
    // for(int i = 1; i <= n; i++){
    //     if(in[i] == out[i]){
    //         cnt++;
    //     }
    // }
    // if(cnt != n){
    //     cout << -1 << "\n";
    //     return 0;
    // }
    // Euler(1);
    
    //Kiểm tra đường đi Euler
    int u = 0, v = 0, cnt = 0;
    
    int save;
    for(int i = 1; i <= n; i++){
        if(in[i] == out[i]){
            cnt++;
        }
        if(in[i] - out[i] == 1){
            u++;
            save = u;
            
        }
        if(out[i] - in[i] == 1){
            v++;
        }
    }
    
    if(!(cnt == n - 2 && u == 1 && v == 1)){
        cout << "Cha lquan gi euler" << "\n";
    }
    else{
        Euler(v);
    }

}
'''

##################################################### LUỒNG ################################################



# Lý thuyết

# Luồng là một hàm f thể hiện giá trị không âm truyền qua cạnh e, c(e) cố định = gtri băng thông của cung
# inflow, outflow 


# Đồ thị thặng dư là đồ thị biểu diễn song song với đồ thị G thể hiện cạnh gốc = cạnh phần dư
# Cạnh phần dư chứa 2 thành phần c(e) - f(e) và f(e)

# Đường tăng thông là đường s -> t mà e vx có thể truyền một lượng luồng cho nó 

# Ford-Fullkerson ý tưởng : cứ tăng thông mà vã 
# bottleneck là cái min{E'} với E' tập hợp cạnh thuộc đường đi P là đường tăng thông của G

# Thủ tục tăng luồng Augment(f,c,P) {b là nút cổ chai của P , với e thuộc P chiều thuận thì f(e) += b; chiều nghịch thì f(eR) -= b; return f (luồng tăng)}
# Ford-Fullkerson {f(e) = 0 mọi e thuộc E, Gf, while( vẫn còn đường tăng thông) thì tìm f và update Gf}


# Thuật toán Emonds-Karp tìm đường tăng thông = BFS O(V*E^2)

# Min-cut = maxflow 


# Đồ thị hai phía là đồ thị chứa 2 tập đỉnh trong 1 tập ko có 2 đỉnh nào nối với nhau





###https://oj.vnoi.info/problem/assign1  

# nghĩa là có n người và n công việc, phải phân chia thế nào  cho thời gian hoàn thành bé nhất
# -> tham lam thằng nào thời gian làm việc ít thì cho làm nhiều:))) vl tư bản

'''
#include <bits/stdc++.h>

using namespace std;

int n;
int a[101][101];

struct EE {
    int n, src, sink;

    vector<vector<int>> adj;  // lưu danh sách kề của đồ thị
    vector<vector<int>> cap;  // capacity: lưu ma trận trọng số của các cạnh
    vector<int> pre;

    EE(int N = 0, int Src = 0, int Sink = 0) {
        n = N; src = Src; sink = Sink;

        adj.assign(n + 5, vector<int>());  // tạo adj danh sách rỗng
        cap.assign(n + 5, vector<int>(n + 5, 0));
        pre.assign(n + 5, -1);
    }

    void add_edge(int u, int v, int w) {
        adj[u].push_back(v);
        adj[v].push_back(u);
        cap[u][v] += w;  // capacity từ u đến v là w
    }

    int BFS() {
        fill(pre.begin(), pre.end(), -1);  // điền full mảng pre = -1
        queue<pair<int, int>> q;
        pre[src] = -2;  // đánh dấu đỉnh nguồn là -2
        q.push({src, 10000000});  // mọi đỉnh thiết lập là dương vô cực
        while (!q.empty()) {
            int u,flow;
            tie(u, flow) = q.front();  // lấy phần tử đầu hàng đợi là u và flow
            q.pop();
            for (int v : adj[u]) {
                if (pre[v] != -1 || cap[u][v] == 0) {  // nếu đã thăm hoặc ko còn dung lượng thì bỏ qua
                    continue;
                }

                pre[v] = u;  // ghi nhận rằng để đến được đỉnh v, chúng ta đã đi qua đỉnh u

                int new_flow = min(flow, cap[u][v]);  // flow cũ trong q, và lượng w từ u đến v

                if (v == sink) {  // nếu v là đỉnh đích thì trả về luồng mới
                    return new_flow;  // để kết thúc BFS và trở lại 1 vòng chạy mới từ luồng mới là v đỉnh
                }

                q.push({v, new_flow});  // đưa cặp mới vào hàng đợi và tiếp tục xét 
            }
        }
        return 0;
    }

    // hàm tính luồng cực đại chính
    int MaxFlow() {
        int ma = 0;

        while (int flow = BFS()) {  // tìm thấy đường tăng thông có thể đi được
            ma += flow;

            // cập nhật đồ thị khi đã thêm được 1 đường
            int cur = sink;  // đỉnh cuối
            while (cur != src) {  // nếu vẫn chưa bằng đỉnh đầu
                int prev = pre[cur];  // prev là đỉnh trước cur 
                cap[prev][cur] -= flow;  // giảm dung lượng của cạnh prev-> cur vì đã dùng prev-> cur rồi
                cap[cur][prev] += flow;  // tăng cạnh cur-> prev, còn theo hướng ngược lại, cộng thêm vì vẫn chưa sài hướng ngược lại
                cur = prev;
            }
        }
        return ma;
    }
};

bool check(int t) {
    int src = 0, sink = 2 * n + 2;  // đỉnh đầu và đỉnh cuối
    EE karp(2 * n + 2, src, sink);  // tạo đồ thị 
    // từ trái sang phải lần lượt là các người và số thời gian làm việc tương ứng của họ
    for (int i = 1; i <= n; i++) {
        karp.add_edge(src, i, 1);  // thêm 1 vào đồ thị nháp, 1 ở đây nghĩa là có thể đưa 1 vào đường đi 0 đến cuối
        for (int j = 1; j <= n; j++) {
            if (a[i][j] <= t) {  // nếu nhỏ hơn lượng việc cần giao
                karp.add_edge(i, n + j, 1);  // thỏa mãn thêm được vào đồ thị
            }
        }
    }
    // Thêm các cạnh từ các đỉnh bên phải tới đỉnh đích
    for (int i = 1; i <= n; i++) {
        karp.add_edge(n + i, sink, 1);
    }

    return karp.MaxFlow() == n;
}

int main() {
    cin >> n;
    // từ trái sang phải lần lượt là các người và số thời gian làm việc tương ứng của họ
    for (int i = 1; i <= n; i++) {  // duyệt từ trái sang phải
        for (int j = 1; j <= n; j++) {
            cin >> a[i][j];
        }
    }
    // tìm giá trị t phù hợp
    int l = 1, r = 10000;
    while (l <= r) {
        int mid = (l + r) / 2;

        if (check(mid)) {
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }

    cout << r + 1 << endl;
    return 0;
}

'''

###########################################   tặc giăng, kosaraju #############################################





#  Thuật Toán Kosaraju 
# CÓ HƯỚNG
# Truy tìm thành phần liên thông mạnh trong đồ thị có hướng

'''   
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<int> adj[1001];  // danh sách kề của đồ thị gốc
vector<int> t_adj[1001];  // danh sách kề của đồ thị chuyển vị
stack<int> st;
bool visited[1001];  // Sửa lỗi chính tả từ 'visted' thành 'visited'

void DFS1(int u) {
    visited[u] = true;
    for (int v : adj[u]) {
        if (!visited[v]) {
            DFS1(v);  // Thêm tham số 'v' vào lời gọi đệ quy DFS1
        }
    }
    st.push(u);  // các u là các đỉnh của các thành phần liên thông con
}

void DFS2(int u) {
    visited[u] = true;
    cout << u << ' ';
    for (int v : t_adj[u]) {
        if (!visited[v]) {  // Sửa lỗi cú pháp từ 'visted' thành 'visited'
            DFS2(v);  // Thêm tham số 'v' vào lời gọi đệ quy DFS2
        }
    }
}

void K() {
    // thực hiện DFS1 để tạo stack st là các đỉnh đi từ dưới lên trên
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

        if (!visited[top]) {  // Sửa lỗi chính tả từ 'visted' thành 'visited'
            cnt++;  // cho đỉnh của thành phần liên thông mạnh vào
            DFS2(top);  // DFS2 các con của đỉnh đó để tìm đỉnh đỉnh của liên thông mạnh tiếp theo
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

# Tặc giăng  ( VÔ HƯỚNG )


# Thuât toán Tarjan có hai ứng dụng chính:
#      -> Tìm khớp và cầu trong đồ thị có hướng
#      -> Tìm thành phần liên thông mạnh trong đồ thị có hướng


# Nếu con của một đỉnh không có đường đi về ông nội của nó,
# thì đỉnh này là khớp. Vì nếu bỏ đỉnh này đi, sẽ tăng thêm 1 thành phần liên thông 

# (Điều này có nghĩa là một đỉnh u được coi là đỉnh khớp nếu có ít nhất
# một đỉnh con v trong cây DFS của u mà không thể quay lại tổ tiên của u trừ khi đi qua u)


# ví dụ A-> u-> v



#### TÌM KHỚP có HƯỚNG #####
'''   


#include <bits/stdc++.h>
using namespace std;



int n,m,t=0 ;


vector<int> adj[1001]; // danh sách kề của đồ thị

int disc[1001], low[1001];  // disc: thời gian đi
bool visited[1001];
bool khop[1001];


void DFS( int u, int par){
    visited[u]= true;
    t++;  // đã đi 1 đỉnh, thời gian 1
    disc[u]= low[u]= t; // tại đỉnh u nguyên sơ chưa có gì thì disc và low= t

    int child=0; // đếm số lượng con của u

    for ( int v: adj[u]){
        if ( v==par){
            continue;  // bỏ qua đỉnh là bố của u
        }

        if (!visited[v]){
            DFS(v,u);  // dfs của v với bố là u
            child+=1;

            low[u]= min(low[u], low[v]); // kiểm tra xem liệu đỉnh v  có thể quay lại một tổ tiên của u mà không đi qua u ko

            // nếu u ko phải bố gốc và v không thể quay lại tổ tiên của mình nếu ko đi qua u:)))
            if ( par!=-1 && disc[u]<= low[v]){
                khop[u]= true;
            }

        }else{
            low[u]= min( low[u],  disc[v]); 
        }

    }

    //nếu u là gốc có con lớn hơn 1 thì u là khớp, bỏ u tạo ra thêm liên thông
    if ( par==-1&& child>1){
        khop[u]= true;
    }

}

void T(){
    for ( int i=1; i<= n; i++){
        if (!visited[i]){
            DFS(i,-1);  
        }
    }

    for ( int i=1; i<= n; i++){
        if ( khop[i]){
            cout<<i<<" ";
        }
    }
}

int main() {
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int x, y;
        cin >> x >> y; 
        adj[x].push_back(y); 
        adj[y].push_back(x); 
    }
    T(); 
    return 0;
}

'''

#### TÌM CẦU có HƯỚNG ####

'''  
#include<bits/stdc++.h>
using namespace std;

int n, m, t = 0;

vector<int> adj[1001];

int disc[1001], low[1001];
bool visited[1001];
bool khop[1001];

vector<pair<int, int>> tmp;
void DFS(int u, int par){
    visited[u] = true;
    t++;
    disc[u] = low[u] = t; 

    for(int v : adj[u]){
        if(v == par) continue;
        
        if(!visited[v]){
            DFS(v, u);

            low[u] = min(low[u] , low[v]); 

            if(disc[u] < low[v]){  // v không thể quay lại tổ tiên của mình nếu ko đi qua u:)))-> bỏ thì tăng
               
               tmp.push_back({u,v});
            }
        }

        else{
            low[u] = min(low[u], disc[v]);
        }
    }



}

void Tarjan(){
    for(int i = 1; i <= n; i++){
        if(!visited[i]){
            DFS(i, -1);
        }
    }

    // for(int i = 1; i <= n; i++){
    //     cout << disc[i] << " " << low[i] << "\n";
    // }

    // kiểm tra khớp 

    for(auto x : tmp){
        cout << x.first << " " << x.second << "\n";
    }
}


int main(){
    cin >> n >> m;
    for(int i = 1; i <= m; i++){
        int x,y; cin >> x >> y;
        adj[x].push_back(y);
        adj[y].push_back(x);
    }
    Tarjan();


}

'''