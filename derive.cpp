#include <iostream>
#include <iomanip>
#include <cmath>
#include <functional>

// Function that calculates the derivative of another function
double compute_derivative(std::functional<double(double)> f, double x, double h = 1e-5) {
    // Central difference formula
    return (f(x + h) - f(x - h)) / (2.0 * h);
}

int main() {
    // Define our mathematical function: f(x) = x^2
    // The exact analytical derivative is f'(x) = 2x
    auto my_function = [](double x) { 
        return x * x; 
    };

    double point = 3.0; // The point x where we want the derivative
    
    // Calculate numerical derivative
    double derivative_value = compute_derivative(my_function, point);

    // Exact theoretical value for f'(3) when f'(x) = 2x is 2 * 3 = 6
    std::cout << std::fixed << std::setprecision(5);
    std::cout << "--- Numerical Differentiation Results ---\n";
    std::cout << "Function:       f(x)  = x^2\n";
    std::cout << "At point:       x     = " << point << "\n";
    std::cout << "Calculated f'(3):       " << derivative_value << "\n";
    std::cout << "Exact Theoretical f'(3): 6.00000\n";

    return 0;
}
