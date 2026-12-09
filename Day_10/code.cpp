#include <iostream>
#include <utility> // Required for std::pair
#include <string>
using namespace std;

void explainpair(){
    pair<int,int> p = {1,3};
    cout << p.first << " " << p.second<<endl;
    pair <int,pair<int,int>> t = {1,{2,3}};
    cout << t.second.first<< " " << p.first<<endl;
    pair <int, pair<int,pair<int,int>>> q = {1,{2,{3,4}}};
    cout << q.second.second.second<< endl;
}
int main(){
    explainpair();
    return 0;
}

