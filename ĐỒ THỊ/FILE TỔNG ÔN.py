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



# TÌM KHỚP CẦU TRONG ĐỒ THỊ CÓ HƯỚNG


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

#### TÌM CẦU Có HƯỚNG ####

'''
# include <bits/stdc++.h>
using namespace std;


int n,m,t;

vector<int> adj[1001];
bool visited[1001];

int disc[1001], low[1001];
vector<pair<int,int >  > temp;

void DFS( int u, int par){
	
	visited[u]= true;
	
	t+=1;
	disc[u]= low[u]= t;
	
	for ( int v: adj[u]){
		if ( par==v){
			continue;
		}
		
		if ( !visited[v]){
			DFS(v,u);
			
			
			low[u]= min( low[u], low[v]);
			if ( disc[u]< low[v]){
				temp.push_back({u,v});
			}
			
		}else{
			low[u]= min( low[u], disc[v]);
		}
	}
	
	
	
}


int main(){
	
	cin>> n>>m;
	for ( int i=1; i<= m; i++){
		int x,y;
		cin>> x>>y;
		adj[x].push_back(y);
	}
	
	for ( int i=1; i<= n; i++){
		if (!visited[i]){
			DFS(i,-1);
		}
	}
	
	for ( auto x: temp){
		cout<< x.first<<" "<< x.second<<endl;
	}
	
	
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
# https://cses.fi/problemset/task/1192
'''   
# include <bits/stdc++.h>
using namespace std;

int n,m;


char a[1001][1001];
bool visited[1001][1001];
int dis[1001][1001];

int i,j,s,t;

int dx[4]={ -1,0,0,1  };
int dy[4]={  0,-1,1,0 }   ;

void DFS( int i, int j){
	visited[i][j]= true;
	for ( int k=0; k<4; k++){
		int i1= i+ dx[k];
		int j1= j+ dy[k];
		
		if ( i1<= n && j1<= m && i1>=0 && j1>= 0 &&  a[i1][j1]=='.'  && !visited[i1][j1] ){
			DFS(i1,j1);
		}	
	}
}

int main(){
	
	cin>> n>>m;
	for ( int i=0; i< n; i++){
		for ( int j=0; j<m; j++){
			cin>> a[i][j];
		}
	}
	i=0;j=0; s=n-1; t= m-1;
	memset(dis, -1, sizeof(dis));
	
	
	DFS(i,j);
	
	int res=0;
	for ( int i=0; i<n; i++){
		for ( int j=0; j<m; j++){
			if (a[i][j]=='.'  && !visited[i][j]){
				DFS(i,j);
				res+=1;
			}
		}
	}
	cout<< res<<endl;
	
}
'''

#  đường đi ngắn nhất sài BFS ->   https://cses.fi/problemset/task/1193
'''
#include <bits/stdc++.h>
using namespace std;

int n, m;
char a[1001][1001];
int dis[1001][1001];
bool visited[1001][1001];
pair<int, int> truy[1001][1001];
int s,t;
int dx[4] = {-1, 1, 0, 0}; 
int dy[4] = {0, 0, -1, 1}; 
char dir[4] = {'U', 'D', 'L', 'R'}; 

bool BFS(int u, int v) {
    queue<pair<int, int>> q;
    q.push({u, v});
    visited[u][v] = true;
    dis[u][v] = 0;

    while (!q.empty()) {
        int x = q.front().first;
        int y = q.front().second;
        q.pop();

        if (x == s && y == t) {
            return true;
        }

        for (int k = 0; k < 4; k++) {
            int i1 = x + dx[k];
            int j1 = y + dy[k];

            if (i1 >= 0 && i1 < n && j1 >= 0 && j1 < m && a[i1][j1] != '#' && !visited[i1][j1]) {
                visited[i1][j1] = true;
                q.push({i1, j1});
                dis[i1][j1] = dis[x][y] + 1;
                truy[i1][j1] = {x, y};
            }
        }
    }

    return false;
}

int main() {
    cin >> n >> m;
    int u, v;

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> a[i][j];

            if (a[i][j] == 'A') {
                u = i;
                v = j;
            }
            if (a[i][j] == 'B') {
                s = i;
                t = j;
            }
        }
    }

    if (BFS(u, v)) {
        cout << "YES" << endl;
        cout << dis[s][t] << endl;

        vector<char> path;
        int x = s, y = t;

        while (x != u || y != v) {
            int a = truy[x][y].first;
            int b = truy[x][y].second;

            for (int i = 0; i < 4; i++) {
                if (x == a + dx[i] && y == b + dy[i]) {
                    path.push_back(dir[i]);  
                    break;
                }
            }

            x = a;
            y = b;
        }

        reverse(path.begin(), path.end());  
        for (char d : path) {
            cout << d;
        }
        cout << endl;
    } else {
        cout << "NO" << endl;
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





# TÌM TỔNG W NHỎ NHẤT SAO CHO ĐI QUA TẤT CẢ CÁC ĐIỂM ( CÂY KHUNG)
'''    
# include <bits/stdc++.h>
using namespace std;


int n,m;

int d;

vector< pair<int, int> > adj[1001];
bool taken[1001];

void Prim(int s){
	// tao qp
	priority_queue<pair< int, int> , vector< pair<int,int> > , greater< pair<int, int> > > qp;
	// truy toi dinh s, nao chua tham them vao qp
	taken[s]= true;
	for ( auto x: adj[s]){
		if (!taken[x.first]){  
			qp.push( {x.second, x.first});  
		}
	}
	while ( !qp.empty()){
		// lay 1 dinh trong qp 
		pair<int, int> top= qp.top();
		qp.pop();
		
		int u= top.second;
		int w= top.first;
		
		if ( !taken[u]){
			d+=w;
			// tiep tuc truy toi dinh s, nao chua tham them vao qp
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


# CHU TRÌNH EULER - là chu trình đi qua tất cả các cạnh ĐÚNG 1 LẦN
# Đường đi Euler đi qua các cạnh đúng 1 lần nhưng ko phải chu trình

# CÓ HƯỚNG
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




#  VÔ HƯỚNG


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


# LUỒNG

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





