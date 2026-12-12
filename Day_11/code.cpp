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
    pair<string,int> person = {"waqas",440};
    cout << person.first <<": " ; cout << person.second << endl;
    vector <int> data;
    data.push_back(1);
    data.push_back(2);
    data.emplace_back(3);
    data.insert(data.begin(),10);
    data.insert(data.begin() + 1,20);
    data.insert(data.begin() + 2,30);
    cout << "Last element: " << data.back() << "\n";
    cout << "First element: " << data.front() << "\n"; // Prints 1
    
}
int main(){
    explainvector();
    return 0;
}