# bài hộp thư
'''

# include <bits/stdc++.h>
using namespace std;

int n,k;

int res= 1e9;

int dp[11][11];

int letter[11];
bool taken[11];

vector<int> save;

void floyd(){
	for ( int k=1; k<= n;k++){
		for ( int i=1; i<= n; i++){
			for ( int j=1; j<= n; j++){
				dp[i][j]= min( dp[i][j], dp[i][k]+ dp[k][j]); // dp[i][j] la duong di ngan nhat tu i->j
			}
		}
	}
}


void Find(){
    int ma = 0;
    int target[n + 1];
    memset(target, 0, sizeof(target));

    for(int i = 1; i <= k; i++){
        target[letter[i]] = 1;
    }

    for(int i = 1; i <= n; i++){
        if(target[i] == 0){  // nếu điểm i không phải hộp thư
            int tmp = 1e8;
            for(int j = 1; j <= k; j++){
                if(j != letter[i]){
                    tmp = min(tmp, dp[letter[j]][i]);  // Tìm khoảng cách ngắn nhất từ `i` đến bất kỳ hộp thư nào
                }
            }

            ma = max(ma, tmp);

        }
    }

    if(res > ma){
        res = ma;
        save.clear();

        for(auto i : letter){
            save.push_back(i);
        }
    }


}


void Try(int i){
    for(int j = letter[i-1] + 1; j <= n - k + 1; j++){
        if(!taken[j]){   // nếu j chưa được chọn
            letter[i] = j; taken[j] = true;// đánh dấu vị trí đã chọn

            if(i == k){  // nếu đã chọn k hộp thư
                Find();
            }
            else{
                Try(i+1);
            }

            taken[j] = false;
        }
    }
}


signed main(){
    cin >> n >> k;

    for(int i = 1; i <= n; i++){
        for(int j = 1; j <= n; j++){
            cin >> dp[i][j];
        }
    }

    floyd();

    Try(1); 

    cout << res << "\n";

    for(int i = 1; i <= k; i++){
        cout << save[i] << " ";
    }

}
'''