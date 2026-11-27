#include <iostream>
#include <stack>
using namespace std;
int main() {
    stack<int> s;
    s.push(10);
    s.push(20);
    s.push(30);
    cout << "Top element: " << s.top() << endl; // Outputs 30
    s.pop();
    cout << "Top element after pop: " << s.top() << endl; // Outputs 20
    cout << "Stack size: " << s.size() << endl;
    cout << "Elements (top to bottom): ";
    while (!s.empty()) {
        cout << s.top() << " ";
        s.pop();
    }
    cout << endl;
    return 0;
}
