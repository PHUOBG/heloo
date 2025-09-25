#bài 1:   https://vinhdinhcoder.net/problem/contestthcsep1_a
'''
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    int a[n], b[n], c[n];
    
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        c[i] +=a[i];
    }
    for (int i = 0; i < n; i++) {
        cin >> b[i];
        c[i] +=b[i];
    }
    for (int i = 0; i < n; i++) {
        cout<<c[i]<<endl;
    }
    sort(c, c + n);
    
    int sum = 0;
    for (int i = 0; i < k; i++) {
        sum += c[i];
    }
    
    cout  << setprecision(10) << sum / 2.0 << endl;

}
'''
'''
n, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
c = [a[i] + b[i] for i in range(n)]

c.sort(reverse=True)

sum_k = sum(c[:k])
print(sum_k/2)
# print(f"{sum_k / 2:.10f}")
'''
# bài 2: https://vinhdinhcoder.net/problem/contestthcsep1_b
'''
n,k= map(int,input().split())
a=[ int (i) for i in input().split()]

def doi(x):
    xx= list(str(x))
    for i in range(len(str(x))):
        if xx[i]<'9':
            xx[i]='9'
            break
    return int(''.join(xx))
b=[]
dic={}
for i in range(n):
    b.append(doi(a[i]))
    dic[i]= b[i]-a[i]
res = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True))
j=1
for i in res:
    if (j<=k):
        a[i]+= res[i]
        j+=1
print(sum(a))


###################   AC  ########
#include<bits/stdc++.h>
using namespace std;
#define int long long

int n, p;
int a[5*1000001], cnt[11][11];

int s=0;

signed main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    bool check = false;
    int cnt1 = 0;
    cin >> n >> p;
    for(int i = 1; i <= n; i++){
        cin >> a[i]; int x = a[i]; 
        int k = 1;
        s += a[i];
        
        while(x != 0){
            
            if(x % 10 != 9){
                cnt1++;
                check = true;
            }
            cnt[k][x % 10]++;
            k++; x /= 10;
        }
    }
    if(!check  ){
        cout << s-p<< "\n"; // nghia la phai chuyen :))
    }
    else{
        for(int i = 10; i >= 1; i--){
            for(int j = 0; j <= 8; j++){
                if(p != 0 && p >= cnt[i][j]){
                    s += cnt[i][j]*(9-j)*pow(10,i-1);
                    p -= cnt[i][j];
                }
                else{
                    s += p*(9-j)*pow(10,i-1);
                    cout << s << "\n";
                    return 0;
                }
            }
        }
        
        cout << s << "\n";
    }
    
}


'''

