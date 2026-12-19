
#include <iostream>
#include <string>
using namespace std;

int main()
{
	string sel_temp;
	cout << "What is you primary temp you want to convert: " << "Faherenheit(f) / Celcius(c) / Kelvin(k)" << " = ";
	cin >> sel_temp;
	string to_conv;
	double input_temp;

	cout << "Type the temprature: ";
	cin >> input_temp;

	if (sel_temp == "f")
	{
		cout << "To what you want to convert: " << "F_to_C" << " or " << "F_to_K" << " = ";
		cin >> to_conv;

		if (to_conv == "c")
		{
			cout << "Converted Temp: " << (input_temp - 32) * 5.0 / 9.0;
		}
		else if (to_conv == "k")
		{
			cout << "Converted Temp: " << ((input_temp - 32) * 5.0 / 9.0) + 273.15;
		}
		else
		{
			cout << "Something was off! The input was not valid.";
		}
	}
	else if (sel_temp == "k")
	{
		cout << "To what you want to convert: " << "K_to_C" << " or " << "K_to_F" << "\n"
			 << "= ";
		cin >> to_conv;

		if (to_conv == "c")
		{
			cout << "Converted Temp: " << input_temp - 273.15;
		}
		else if (to_conv == "f")
		{
			cout << "Converted Temp: " << ((input_temp - 273.15) * 9.0 / 5.0) + 32;
		}
		else
		{
			cout << "Something was off! The input was not valid.";
		}
	}
	else if (sel_temp == "c")
	{
		cout << "To what you want to convert: " << "C_to_F" << " or " << "C_to_K" << "\n"
			 << "= ";
		cin >> to_conv;

		if (to_conv == "f")
		{
			cout << "Converted Temp: " << (input_temp * 9.0 / 5.0) + 32;
		}
		else if (to_conv == "k")
		{
			cout << "Converted Temp: " << input_temp + 273.15;
		}
		else
		{
			cout << "Something was off! The input was not valid.";
		}
	}
	else
	{
		cout << "Something was off! The input was not valid.";
	}

	cout << "\n";
	return 0;
}
