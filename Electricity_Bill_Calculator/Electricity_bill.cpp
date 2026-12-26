#include <iostream>
using namespace std;
/*
Slab          Units Charged    Rate      Cost
First 100     100              ₹2        ₹200
101–200       100              ₹3        ₹300
201–300       100              ₹5        ₹500
Above 300     Remaining        ₹7        Variable
------------------------------------------------
Total                                      Final Bill
*/
int main() {
	cout << "Electricity Bill\n";
	int user_input;
	cout << "Enter the units consumed: ";
	cin >> user_input;
	cout << "\n";
	int bill = 00;
	if (cin.fail()) {
		cout << "Invalid Input";
	}
	else if (user_input <= 0) {
		cout << "Invalid Input";
	}
	else if (user_input <=100)
	{
		bill = ((user_input) * 2);
	}
	else if (user_input > 100 && user_input <= 200)
	{
		bill = (100 * 2) + ((user_input - 100) * 3);
	}
	else if (user_input > 200 && user_input <= 300)
	{
		bill = (100 * 2) + (100 * 3) + ((user_input - 200) * 5);
	}
	else {
		bill = (100 * 2) + (100 * 3) +(100 * 5) + ((user_input - 300) * 7);
	}

	cout << "The total bill: " << bill << "\n";
	return 0;
}
