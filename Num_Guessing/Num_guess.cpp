#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int main()
{
	srand(time(0));
	int secret = rand() % 100 + 1;
	int guess;

	cout << "Guess (1-100): ";
	cin >> guess;

	while (guess != secret)
	{
		if (guess < secret)
		{
			cout << "Too low\n";
		}
		else
		{
			cout << "Too high\n";
		}
		cout << "Guess again: ";
		cin >> guess;
	}

	cout << "Correct!\n";
	return 0;
}
