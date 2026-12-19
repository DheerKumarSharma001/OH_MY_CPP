#include <iostream>
#include <string>
using namespace std;

string check_even_odd(int user_num) {
	if (user_num % 2 == 0) {
		return "Even";
	} else {
		return "Odd";
	}
}

int main() {
	cout << "Enter a number: ";
	int user_num;
	cin >> user_num;
	cout << check_even_odd(user_num) << "\n";
	return 0;
}
