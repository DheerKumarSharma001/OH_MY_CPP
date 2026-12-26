#include <iostream>
#include <string>
#include <iomanip>
using namespace std;
double balance = 1000.00;
void deposit(double amt)
{
	balance += amt;
}
void withdraw(double amt)
{
	balance -= amt;
}

int main() {
	cout << fixed << setprecision(2);
	cout << "ATM SIMULATIONS" << "\n";
	cout << "Current Balance: " << balance << "\n"
		 << "What action you want to perform: " << "\n"
		 << "Deposit(d), Withdraw(w): ";
	string user_input;
	cin >> user_input;
	if (user_input == "w")
	{
		double amt_input;
		cout << "Enter the amount: ";
		cin >> amt_input;
		if (amt_input > balance)
		{

			cout << "Withdrawn amount is much higher than amount available\n";
		}
		else
		{
			withdraw(amt_input);
			cout << "Current amount: " << balance << "\n";
		}
	}
	else if (user_input == "d")
	{
		double amt_input;
		cout << "Enter the amount: ";
		cin >> amt_input;
		if (amt_input <= 0)
		{
			cout << "Invalid amount entered.";
		}
		else
		{
			deposit(amt_input);
			cout << "Current amount: " << balance << "\n";
		}
	}
	else
	{
		cout << "Input value not defined.\n";
	}
	return 0;
}
