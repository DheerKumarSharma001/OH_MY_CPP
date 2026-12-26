#include <iostream>
using namespace std;

int main() {
	cout << "Grade Calculator:\n";
	cout << "Enter the Score (0-100): ";
	int score;
	cin >> score;
	if (cin.fail()) {
		cout << "Invalid Input.";
	}
	else if (score < 0) {
		cout << "Really! The Entered input is wrong";
	}
	else if (score < 50)
	{
		cout << "\nGrade: ";
		cout << "D";
	}
	else if (score < 80)
	{
		cout << "\nGrade: ";
		cout << "C";
	}
	else if (score < 90)
	{
		cout << "\nGrade: ";
		cout << "B";
	}
	else if (score <= 100)
	{
		cout << "\nGrade: ";
		cout << "A";
	}
	else {
		cout << "Invalid input.";
	}
	cout << "\n";
	return 0;
}
