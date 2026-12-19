// Simple Calculator
#include <iostream>
#include <string>
using namespace std;

double add(double a, double b){
	return a + b;
}

double difference(double a, double b) {
	return a - b;
}

double division(double a, double b) {
	return a / b;
}

double product(double a, double b){
	return a * b;
}

int main() {
	cout << "What would you like to do?" << "\n" << "addition for add, difference for difference, product for product, division for division" << "\n" ;
	double first_num, second_num;
	cout << "First Number: ";
	cin >> first_num;
	cout << "Second Number: ";
	cin >> second_num;
	cout << "What do wanna do? : ";
	string user_input;
	cin >> user_input;
	if (user_input == "addition") {
		cout << first_num << "+" << second_num << "= " << add(first_num, second_num) << "\n";
	} else if (user_input == "difference")
	{
		cout << first_num << "-" << second_num << "= " << difference(first_num, second_num) << "\n";
	} else if (user_input == "multiplication")
	{
		cout << first_num << "*" << second_num << "= " << product(first_num, second_num) << "\n";
	} else if (user_input == "division")
	{
		cout << first_num << "/" << second_num << "= " << division(first_num, second_num) << "\n";
	} else {
		cout << "= " << "Existing because no valid input was given.";
	}
	return 0;
}

