# Lý thuyết tìm kiếm nhị phân trên mảng số thực

# code mẫu
 
 
# dùng for
'''
#include<bits/stdc++.h>
using namespace std;

// hàm check điều kiện
bool check(double  x){
    // xử lý

    return true; 
}

int main(){
    double l = bừa, r = bừa;
    
    for(int i = 1; i <= 100; i++){
        double mid = (l + r) / 2.0; // chia 2.0 not 2

        if(check(mid)){
            r = mid; // loại nửa phải
        }
        else{
            l = mid // loại nửa trái
        }

    }
    if(check(l)){
        cout << l << "\n";
    }
    else{
        cout << r << "\n";
    }
'''



# dùng while 

'''  
#include<bits/stdc++.h>
using namespace std;


// Sai số tuyệt đối ( e )
bool check(double  x){
    // xử lý

    return true; // hoặc false tùy theo logic
}

int main(){
    double l = bừa, r = bừa;
    
    while(r - l >= 1E-10){
        double mid = (l + r) / 2.0;

        if(check(mid)){
            r = mid;
        }
        else{
            l = mid;
        }
    }

    // check 1 lần nữa

}'''




