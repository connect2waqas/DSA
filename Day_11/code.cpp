#include <iostream>
#include <utility> // Required for std::pair
#include <string>
#include <vector> // Required header for std::vector
using namespace std;

void explainvector(){
    vector <int> v;
    v.push_back(1);
    v.emplace_back(2);
    vector<pair<int,int>>vec;
    v.emplace_back(1,2);

    vector<int> v1(5,100);
    vector<int> v2(5);

}
int main(){

    return 0;
}