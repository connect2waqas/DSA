#include <iostream>
#include <utility>  // Provides std::pair
#include <vector>   // Provides std::vector
#include <string>   // Provides std::string

using namespace std;

void explainVector()
{
    // Create an empty vector and vectors with initial values.
    vector<int> v;
    vector<int> v1(5, 100); // Five elements, each equal to 100
    vector<int> v2(5);      // Five elements, each initialized to 0

    // Store and access a pair of values.
    pair<string, int> person = {"waqas", 440};
    cout << person.first << ": " << person.second << '\n';

    // Add elements to the end of the vector.
    vector<int> data;
    data.push_back(1);
    data.push_back(2);

    // Insert elements at specific positions.
    data.insert(data.begin(), 10);       // Insert 10 at the beginning
    data.insert(data.begin() + 1, 20);   // Insert 20 at index 1
    data.insert(data.begin() + 2, 30);   // Insert 30 at index 2
    cout << "First element: " << data.front() << '\n';
    cout << "Last element: " << data.back() << '\n';
    cout << "Size: " << data.size() << '\n';
    cout << "Is empty: " << (data.empty() ? "yes" : "no") << '\n';
}

int main()
{
    explainVector();
    vector<int> number;
    number.push_back(20);
    number.push_back(30);
    number.push_back(40);
    number.push_back(50);
    vector<int> :: iterator it;
    // it = number.begin();
    // cout << *it;
    // it++;
    // cout << *it;
    // it++;
    // cout <<*it;
    for (it = number.begin(); it!= number.end();++it){
        cout << *it << " ";
    }
    cout << number[0];
    return 0;
}