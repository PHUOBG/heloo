# py
'''
prime= [ True for i in range(1000001)]
prime[1]= False
p=2
while (p*p<=1000001):
    if (prime[p]==True):
        for i in range(p*p,1000001,p):
            prime[i]=False
    p+=1
'''
# c++
'''

int prime[1000001];

void bns() {
    fill(prime, prime + 1000001, 1);  
    prime[1] = 0;  
    for (int j = 2; j * j <= 1000001; j++) {
        if (prime[j] == 1) {
            for (int i = j * j; i <= 1000001; i += j) {
                prime[i] = 0;  
            }
        }
    }
}
'''


