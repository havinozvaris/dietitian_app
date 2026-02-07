#include <iostream>
using namespace std;

int main() { 
    double weight , height_cm;

    cin >> weight >> height_cm;

    double height_m = height_cm / 100.0;
    double bmi = weight / (height_m * height_m);

    cout << bmi;

    return 0 ;
}