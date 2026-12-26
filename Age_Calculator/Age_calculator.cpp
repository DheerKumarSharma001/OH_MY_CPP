#include <iostream>
#include <ctime>
using namespace std;

int main()
{
	time_t t_now = time(0);
	tm currentTime = *localtime(&t_now);
	int user_input;
	cout << "Enter your birth year: ";
	cin >> user_input;
	cout << "You are " << (currentTime.tm_year + 1900) - user_input << " year old." << "\n";

	return 0;
}
